# O ET de Varginha, Parte 1
Refazer o vídeo (precisa de Node 22, ffmpeg, Python com numpy e scipy), dentro desta pasta:

    python3 trilha.py
    ffmpeg -y -i raw2.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 assets/mix.wav
    npx hyperframes render -o parte-1.mp4 --fps 30
