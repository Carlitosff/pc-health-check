N=$1;H=$((N/2));rm -f p1.mp4 p2.mp4
node film.mjs v 0 $H p1.mp4 >r1.log 2>&1 & node film.mjs v $H $N p2.mp4 >r2.log 2>&1 & wait
printf "file p1.mp4\nfile p2.mp4\n" > l.txt; ffmpeg -v error -y -f concat -i l.txt -i mix.wav -b:v 10500k -maxrate 14M -bufsize 20M -c:v libx264 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest $2
