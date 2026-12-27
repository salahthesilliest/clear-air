O="$1"; t(){ perl -e 'alarm shift; exec @ARGV' "$@"; }
(cd /tmp/site; python3 -m http.server 8099 > /dev/null 2>&1 &)
IDS=$(xcrun simctl list devices available -j | python3 -c "import json,sys;d=json.load(sys.stdin)['devices'];L=[x for k,v in sorted(d.items(),reverse=True) if 'iOS' in k for x in v if 'iPhone' in x['name']];print(' '.join(x['udid'] for x in sorted(L,key=lambda x:'Air' not in x['name'])[:4]))")
for U in $IDS; do
  echo "try $U" >> $O/log.txt; t 60 xcrun simctl boot $U >> $O/log.txt 2>&1; t 240 xcrun simctl bootstatus $U -b >> $O/log.txt 2>&1; sleep 10
  if t 90 xcrun simctl openurl $U "http://localhost:8099/index.html" >> $O/log.txt 2>&1; then break; fi
  t 40 xcrun simctl shutdown $U >> $O/log.txt 2>&1
done
sleep 25
for n in 0 0.7 1.6 2.6 3.6 4.4 5.2 6.4 8.5 9.6 10.6 11.2 11.6 12.6 13.6 14.6 15.6 16.6 17.6 18.6 19.6 20.6 21.6 22.6 23.6 24.6 60; do
  t 30 xcrun simctl openurl $U "http://localhost:8099/w/?n=$n" >> $O/log.txt 2>&1; sleep 6; t 25 xcrun simctl io $U screenshot --type=jpeg $O/w-$(printf %04.1f $n).jpg > /dev/null 2>&1
done
exit 0
