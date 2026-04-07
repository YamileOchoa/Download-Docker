from flask import Flask, request, jsonify, send_file, render_template_string
import yt_dlp
import os
import uuid
import socket
app = Flask(__name__)
DOWNLOAD_FOLDER = "/tmp/downloads"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)
HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Instagram Downloader</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: #f5f5f3;
            color: #111;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .card {
            background: #fff;
            border: 1px solid #e5e5e3;
            border-radius: 12px;
            padding: 36px 32px;
            width: 100%;
            max-width: 460px;
        }
        h1 { font-size: 1.4rem; font-weight: 600; margin-bottom: 4px; }
        .subtitle { color: #888; margin-bottom: 6px; font-size: 0.85rem; }
        .hostname { color: #bbb; font-size: 0.72rem; margin-bottom: 24px; }
        hr { border: none; border-top: 1px solid #eee; margin: 20px 0; }
        input {
            width: 100%;
            padding: 11px 14px;
            border-radius: 8px;
            border: 1px solid #ddd;
            background: #fafaf8;
            color: #111;
            font-size: 0.9rem;
            margin-bottom: 10px;
            outline: none;
            transition: border-color 0.15s;
        }
        input:focus { border-color: #999; }
        input::placeholder { color: #bbb; }
        button {
            width: 100%;
            padding: 11px;
            background: #111;
            color: #fff;
            border: none;
            border-radius: 8px;
            font-size: 0.9rem;
            font-weight: 500;
            cursor: pointer;
            transition: opacity 0.15s;
        }
        button:hover { opacity: 0.75; }
        #status {
            margin-top: 14px;
            padding: 12px 14px;
            border-radius: 8px;
            display: none;
            font-size: 0.85rem;
            line-height: 1.5;
        }
        .success { background: #f0faf4; color: #276749; border: 1px solid #b7e4c7; display: block !important; }
        .error   { background: #fff5f5; color: #9b2020; border: 1px solid #fcc;    display: block !important; }
        .loading { background: #f0f6ff; color: #1a4a8a; border: 1px solid #c3d9f7; display: block !important; }
        a.dl-link {
            display: block;
            margin-top: 8px;
            color: inherit;
            font-weight: 600;
            text-decoration: underline;
        }
        .tip {
            font-size: 0.75rem;
            color: #aaa;
            line-height: 1.6;
        }
    </style>
</head>
<body>
    <div class="card">
        <h1>Instagram downloader</h1>
        <p class="subtitle">Descarga Reels e IGTV de Instagram</p>
        <p class="hostname">Host: {{ hostname }}</p>
        <input type="text" id="url" placeholder="https://www.instagram.com/reel/..." />
        <button onclick="download()">Descargar video</button>
        <div id="status"></div>
        <hr>
        <p class="tip">Solo funciona con publicaciones publicas.<br>Formatos soportados: Reels, IGTV, posts con video.</p>
    </div>
    <script>
        async function download() {
            const url = document.getElementById('url').value.trim();
            const status = document.getElementById('status');
            if (!url) {
                status.className = 'error';
                status.textContent = 'Ingresa una URL valida de Instagram.';
                return;
            }
            status.className = 'loading';
            status.innerHTML = 'Descargando video, por favor espera...';
            try {
                const res = await fetch('/download', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ url })
                });
                const data = await res.json();
                if (res.ok) {
                    status.className = 'success';
                    status.innerHTML = 'Video listo. <a class="dl-link" href="/file/' + data.filename + '" download>Haz clic aqui para guardar el video</a>';
                } else {
                    status.className = 'error';
                    status.textContent = 'Error: ' + data.error;
                }
            } catch (e) {
                status.className = 'error';
                status.textContent = 'Error de conexion.';
            }
        }
    </script>
</body>
</html>
"""
@app.route('/')
def index():
    return render_template_string(HTML, hostname=socket.gethostname())
@app.route('/download', methods=['POST'])
def download():
    data = request.get_json()
    url = data.get('url', '').strip()
    if not url or 'instagram.com' not in url:
        return jsonify({'error': 'URL inválida. Solo se aceptan URLs de Instagram.'}), 400
    filename = f"{uuid.uuid4().hex}.mp4"
    output_path = os.path.join(DOWNLOAD_FOLDER, filename)
    ydl_opts = {
        'outtmpl': output_path,
        'format': 'best[ext=mp4]/best',
        'quiet': True,
        'no_warnings': True,
    }
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        return jsonify({'filename': filename})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
@app.route('/file/<filename>')
def serve_file(filename):
    path = os.path.join(DOWNLOAD_FOLDER, filename)
    if not os.path.exists(path):
        return jsonify({'error': 'Archivo no encontrado'}), 404
    return send_file(path, as_attachment=True, download_name='instagram_video.mp4')
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)