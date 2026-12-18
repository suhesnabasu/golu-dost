python3 gen_episode.py ../ep && node snap.js $1 || exit 1
i=""; n=0; for t in ${1//,/ }; do i="$i -i /tmp/s_$t.png"; n=$((n+1)); done
ffmpeg -y -loglevel error $i -filter_complex "hstack=$n,scale=2000:-1" $2
