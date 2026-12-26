# hoja de pruebas: 2 instantes por plano -> sheet_N.jpg
bash mk.sh; rm -f st_*.jpg; node film.mjs st "$@" > ev.txt 2>err.txt; cat err.txt|head; tail -1 ev.txt
montage $(ls st_*.jpg) -resize 480x -tile 5x -geometry +4+4 sheet.jpg
