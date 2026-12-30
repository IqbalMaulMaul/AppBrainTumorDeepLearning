"""Run both local servers; Ctrl+C stops only the processes started here."""
import shutil
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main():
    node = shutil.which('node')
    vite = ROOT / 'frontend/node_modules/vite/bin/vite.js'
    if not node or not vite.is_file():
        raise SystemExit('Pasang Node.js dan jalankan npm ci di folder frontend terlebih dahulu.')
    for port in (8000, 5173):
        with socket.socket() as probe:
            if probe.connect_ex(('127.0.0.1', port)) == 0:
                raise SystemExit(f'Port {port} sedang dipakai. Hentikan server sebelumnya atau gunakan dua terminal sesuai README.')
    commands = [
        ([sys.executable, '-m', 'uvicorn', 'app.main:app', '--host', '127.0.0.1', '--port', '8000'], ROOT / 'backend'),
        ([node, str(vite), '--host', '127.0.0.1', '--port', '5173', '--strictPort'], ROOT / 'frontend'),
    ]
    processes = []
    try:
        for command, directory in commands:
            processes.append(subprocess.Popen(command, cwd=directory))
        print('\nMemuat checkpoint asli. Tunggu hingga backend siap...', flush=True)
        for _ in range(90):
            if any(process.poll() is not None for process in processes):
                raise SystemExit('Server berhenti. Lihat pesan error di terminal ini.')
            try:
                with urllib.request.urlopen('http://127.0.0.1:8000/api/v1/health', timeout=1) as response:
                    print('\nAplikasi: http://127.0.0.1:5173\nAPI docs: http://127.0.0.1:8000/docs\nTekan Ctrl+C untuk menghentikan keduanya.\n', flush=True)
                    break
            except (urllib.error.URLError, TimeoutError):
                time.sleep(1)
        else:
            raise SystemExit('Backend belum siap dalam 90 detik. Periksa checkpoint dan log.')
        while all(process.poll() is None for process in processes):
            time.sleep(1)
    except KeyboardInterrupt:
        print('\nMenghentikan server lokal...')
    finally:
        for process in processes:
            if process.poll() is None:
                process.terminate()
        for process in processes:
            try:
                process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                process.kill()


if __name__ == '__main__':
    main()
