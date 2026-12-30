"""Create the lecturer's aplikasi/ folder without dependencies, local env, or caches."""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    destination = ROOT / 'aplikasi'
    def excluded(directory, names):
        folders = {'node_modules', 'dist', '.venv', '__pycache__', '.pytest_cache', 'test-results'}
        return [name for name in names if name in folders or name.endswith('.tsbuildinfo')
                or (name.startswith('.env') and name != '.env.example')]
    for name in ('backend', 'frontend', 'assets', 'research', 'docs', 'evidence', 'scripts'):
        shutil.copytree(ROOT / name, destination / name, ignore=excluded, dirs_exist_ok=True)
    for name in ('run_local.py', 'run_local.bat', 'README.md', 'project_manifest.json', '.gitignore'):
        shutil.copy2(ROOT / name, destination / name)
    shutil.copy2(ROOT / 'README.md', destination / 'README.txt')
    shutil.copytree(ROOT / 'evidence/test_results', destination / 'test-evidence', dirs_exist_ok=True)
    shutil.copytree(ROOT / 'evidence/screenshots', destination / 'screenshots', dirs_exist_ok=True)
    video = ROOT / 'evidence/video/video_demo.mp4'
    if video.is_file():
        shutil.copy2(video, destination / 'video_demo.mp4')
    print(f'Submission aplikasi: {destination}')
    print('Checkpoint asli disertakan di backend/models/. Tidak ada node_modules atau .env lokal.')


if __name__ == '__main__':
    main()
