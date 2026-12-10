"""Renderiza "Átomo ocular" a un video MP4 (1920x1080, 30 fps, con música).

Uso:
    python herramientas/renderizar_video.py index.html atomo-ocular.mp4

Requisitos: Python 3.9+, `pip install playwright`, `playwright install chromium`
y ffmpeg en el PATH.
"""
import asyncio, base64, os, pathlib, shutil, subprocess, sys, tempfile, time
from playwright.async_api import async_playwright

HTML = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html").resolve()
OUT = sys.argv[2] if len(sys.argv) > 2 else "atomo-ocular.mp4"
FPS = int(sys.argv[3]) if len(sys.argv) > 3 else 30
W, H = 1920, 1080


async def main():
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    async with async_playwright() as p:
        kw = {"executable_path": chrome} if chrome else {}
        browser = await p.chromium.launch(**kw)
        page = await browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        await page.goto(HTML.as_uri() + "?render")
        await page.wait_for_function("window.__film")
        dur = await page.evaluate("__film.DUR")

        print("Generando la banda sonora…", flush=True)
        wav_path = os.path.join(tempfile.gettempdir(), "atomo-ocular.wav")
        pathlib.Path(wav_path).write_bytes(base64.b64decode(await page.evaluate("__film.soundtrack()")))
        await page.reload()
        await page.wait_for_function("window.__film")

        ff = subprocess.Popen([
            "ffmpeg", "-y", "-loglevel", "error",
            "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
            "-i", wav_path, "-t", str(dur),
            "-vf", "hqdn3d=2:2:6:6", "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT,
        ], stdin=subprocess.PIPE)

        n, t0 = int(dur * FPS), time.time()
        for i in range(n):
            data = await page.evaluate(f"__film.frame({i / FPS})")
            ff.stdin.write(base64.b64decode(data.split(",", 1)[1]))
            if i % 300 == 0:
                print(f"Cuadro {i}/{n} · {time.time() - t0:.0f} s", flush=True)
        ff.stdin.close()
        ff.wait()
        await browser.close()
        print("Listo:", OUT)


asyncio.run(main())
