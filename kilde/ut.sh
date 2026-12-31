# bygger og legger alt i repoet
set -e
R=/home/claude/maestro; cd /home/claude/piano
python3 build.py https://claude.ai/artifact/4FfYY5YBUGMhyFqdidNNwv
mkdir -p $R/tale $R/kilde/scan $R/kilde/src $R/kilde/web $R/kilde/tale
python3 build_web.py $R
cp app.src.html *.js *.json *.b64 build.py build_web.py tale.py dbg.py merge_lyd.py mt.py t2[0-9].py t3[0-9].py t4[0-9].py ut.sh $R/kilde/ 2>/dev/null || true
rm -f $R/kilde/kopi.json $R/kilde/piano.b64 $R/kilde/mic.?.js; cp web/sw.js web/*.png web/logo.webp $R/kilde/web/; cp tale/tekst.json $R/kilde/tale/; cp scan/index.src.html $R/kilde/scan/
find src -maxdepth 1 -type f -size -3M -exec cp {} $R/kilde/src/ \;
