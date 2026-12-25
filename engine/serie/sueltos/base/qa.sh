f=$1; ffprobe -v error -show_entries stream=codec_name,width,height,duration -show_entries format=size -of compact $f; rm -rf qa; mkdir qa; ffmpeg -v error -i $f -vf "fps=2,scale=300:-1" qa/%03d.jpg; montage qa/*.jpg -tile 8x -geometry +3+3 qa.jpg
ffmpeg -hide_banner -i $f -af volumedetect,ebur128 -f null - 2>&1 | grep -E "mean_volume|max_volume|I:" | tail -3
sed "s/capitulo-2-paco-y-la-noria.mp4/$f/" /home/claude/vpd/engine/serie/cap02/w.py > w.py; python3 w.py 2>/dev/null
