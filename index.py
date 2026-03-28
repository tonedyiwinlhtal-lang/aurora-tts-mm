import os
import asyncio
from flask import Flask, request, send_file, jsonify, send_from_directory
from flask_cors import CORS
import edge_tts

app = Flask(__name__)
CORS(app)

# Vercel ပေါ်မှာ file ခေတ္တသိမ်းဖို့ /tmp folder ကို သုံးရပါမယ်
OUTPUT_DIR = "/tmp"

async def generate_audio_logic(text, voice, speed, output_path):
    speed_str = f"{speed:+d}%"
    communicate = edge_tts.Communicate(text, voice, rate=speed_str)
    await communicate.save(output_path)

@app.route('/')
def index():
    return send_from_directory('../frontend', 'index.html')

@app.route('/frontend/<path:path>')
def send_frontend_static(path):
    return send_from_directory('../frontend', path)

@app.route('/api/generate-tts', methods=['POST'])
def generate_tts():
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        voice = data.get('voice', 'my-MM-ThihaNeural')
        speed = int(data.get('speed', 0))
        filename = data.get('filename', 'audio').strip()
        
        if not text:
            return jsonify({'error': 'Please enter some text.'}), 400
            
        output_filename = f"{filename}.mp3"
        output_path = os.path.join(OUTPUT_DIR, output_filename)
        
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(generate_audio_logic(text, voice, speed, output_path))
        
        return jsonify({'message': 'Audio generated', 'filename': output_filename}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/download-audio/<filename>')
def download_audio(filename):
    path = os.path.join(OUTPUT_DIR, filename)
    if os.path.exists(path):
        return send_file(path, as_attachment=True)
    return jsonify({'error': 'File not found'}), 404
