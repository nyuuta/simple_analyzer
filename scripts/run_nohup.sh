cd "$(dirname "$0")/.."
nohup python3 -m simple_analyzer.main > nohup.out 2>&1 &
echo "started in the backround"
