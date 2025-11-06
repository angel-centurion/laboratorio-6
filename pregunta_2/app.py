import os
import yt_dlp
from flask import Flask, render_template, request, url_for

app = Flask(__name__)

DOWNLOAD_FOLDER = 'static/downloads'

if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

@app.route('/', methods=['GET', 'POST'])
def downloader():
    if request.method == 'POST':
        url = request.form['video_url']
        
        file_info = {}
        
        def my_hook(d):
            if d['status'] == 'finished':
                file_info['filename'] = os.path.basename(d['filename'])

        ydl_opts = {
            'outtmpl': os.path.join(DOWNLOAD_FOLDER, '%(title)s.%(ext)s'),
            'progress_hooks': [my_hook],
            'format': 'best',
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])
            
            if 'filename' in file_info:
                file_url = url_for('static', filename=f'downloads/{file_info["filename"]}')
                
                return render_template('downloader.html', 
                                       success=True, 
                                       file_url=file_url, 
                                       filename=file_info['filename'])
            else:
                return render_template('downloader.html', error="Error al procesar el archivo.")

        except Exception as e:
            return render_template('downloader.html', error=f"Error: {str(e)}")
    
    return render_template('downloader.html')

if __name__ == '__main__':
    # Modificado para ejecutarse en el puerto 5000
    app.run(debug=True, port=5000)