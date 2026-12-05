#!/usr/bin/env python3
"""Check the distributed showcase and optionally probe its public MP4."""

import argparse
import hashlib
import json
import math
import shutil
import subprocess
import sys
from decimal import Decimal
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
EVIDENCE = ROOT / 'evidence' / 'production-cases.json'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    sha256 = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(64 * 1024), b''):
            sha256.update(block)
    return sha256.hexdigest()


def verify_assets(data):
    assets = data['assets']
    seen = set()
    for entry in assets:
        relative = entry['path']
        path = (ROOT / relative).resolve()
        require(path.is_relative_to(ROOT / 'assets'), f'asset outside assets directory: {relative}')
        require(relative not in seen, f'duplicate asset: {relative}')
        require(path.is_file(), f'missing asset: {relative}')
        require(path.stat().st_size == entry['bytes'], f'asset size mismatch: {relative}')
        require(digest(path) == entry['sha256'], f'asset checksum mismatch: {relative}')
        seen.add(relative)
    require(seen == {p.relative_to(ROOT).as_posix() for p in (ROOT / 'assets').iterdir() if p.is_file()}, 'manifest and assets directory differ')
    return seen


def verify_cases(data):
    cases = data['cases']
    episode = cases['ep06']
    shots = episode['shots']
    require(len(shots) == episode['successful_jobs'] > 0, 'EP06 successful job count mismatch')
    require(len({row['shot_id'] for row in shots}) == len(shots), 'EP06 duplicate shot ID')
    require(all(row['status'] == 'succeeded' and row['output_hash_matches_receipt'] is True for row in shots), 'EP06 shot evidence is incomplete')
    require(sum(row['requested_seconds'] for row in shots) == episode['requested_seconds'], 'EP06 requested duration mismatch')
    cost = sum(Decimal(str(row['recorded_cost_cny'])) for row in shots)
    require(cost == Decimal(str(episode['recorded_generation_cost_cny'])), 'EP06 generation cost mismatch')
    require(episode['g3'] is False and episode['can_publish'] is False, 'EP06 release fields differ from the case receipt')
    for cut in (episode['watch_cut'], cases['ep03_recut']['original'], cases['ep03_recut']['derivative']):
        frame_rate = float(Fraction(cut['frame_rate']))
        expected_seconds = cut['frames'] / frame_rate
        require(math.isclose(expected_seconds, cut['video_duration_seconds'], rel_tol=0, abs_tol=1 / frame_rate), 'recorded video duration and frame count disagree')
    recut = cases['ep03_recut']
    require(recut['new_generation_posts'] == 0 and recut['master_overwritten'] is False, 'unexpected EP03 recut scope')
    factory = cases['unpaid_factory']
    require(factory['paid'] is False and factory['g3'] is False, 'factory run scope differs from its receipt')
    require(factory['steps_ok'] + factory['steps_failed'] == factory['steps_total'], 'factory step totals disagree')


def probe_excerpt(excerpt, asset_paths):
    require(excerpt['path'] in asset_paths, 'excerpt missing from asset manifest')
    ffprobe = shutil.which('ffprobe')
    require(ffprobe, 'ffprobe is required for --probe-media')
    command = [
        ffprobe, '-v', 'error', '-count_frames',
        '-show_entries', 'format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,nb_read_frames,duration',
        '-of', 'json', str(ROOT / excerpt['path']),
    ]
    result = subprocess.run(command, check=True, capture_output=True, text=True, timeout=30)
    media = json.loads(result.stdout)
    streams = media['streams']
    require(len(streams) == 1 and streams[0]['codec_type'] == 'video', 'expected one video-only stream')
    video = streams[0]
    require(video['codec_name'] == excerpt['video_codec'], 'unexpected MP4 video codec')
    require((video['width'], video['height']) == (excerpt['width'], excerpt['height']), 'unexpected MP4 dimensions')
    require(Fraction(video['avg_frame_rate']) == Fraction(excerpt['frame_rate']), 'unexpected MP4 frame rate')
    require(int(video['nb_read_frames']) == excerpt['frames'], 'unexpected MP4 frame count')
    duration = float(media['format']['duration'])
    require(math.isclose(duration, excerpt['container_duration_seconds'], rel_tol=0, abs_tol=0.001), 'unexpected MP4 container duration')
    require(math.isclose(float(video['duration']), excerpt['video_duration_seconds'], rel_tol=0, abs_tol=0.001), 'unexpected MP4 video duration')
    print(f"MP4 verified ({video['width']} × {video['height']}, {video['nb_read_frames']} frames, {duration:.2f} s, silent).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--probe-media', action='store_true', help='Compare the MP4 streams with the recorded excerpt properties using ffprobe.')
    args = parser.parse_args()
    try:
        data = json.loads(EVIDENCE.read_text(encoding='utf-8'))
        require(data['schema_version'] == 1, 'unsupported evidence schema version')
        asset_paths = verify_assets(data)
        verify_cases(data)
        print(f'Verified {len(asset_paths)} asset checksums and {len(data["cases"])} case records.')
        if args.probe_media:
            probe_excerpt(data['excerpt'], asset_paths)
    except (OSError, ValueError, KeyError, TypeError, ArithmeticError, subprocess.SubprocessError) as error:
        print(f'Verification failed: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
