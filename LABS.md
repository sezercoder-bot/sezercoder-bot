# Three experiments you can reproduce offline

I use these exercises to check how a program handles missing observations, incomplete input and changes in model quality. Run each command from the root of the linked project. Use a separate working copy for any files you create.

## 1 · Follow an event across a report

In [AĞKOR](https://github.com/sezercoder-bot/agkor), run the same six events with two different thresholds using Python 3.10 or later.

~~~sh
python3 watch.py events.jsonl --once --threshold 3
python3 watch.py events.jsonl --once --threshold 4
~~~

The first run flags lines 4, 5 and 6. The second retains the group change on line 6. Four sign-in failures appear in the file, but only three belong to the same Windows account and host. Changing one threshold alters which events deserve review without changing the underlying observations.

Next, in [Digital Forensics Lab](https://github.com/sezercoder-bot/digital-forensics-lab), try a different kind of threshold.

~~~sh
python3 timeline.py case-01 --sessions 130
python3 timeline.py case-01 --sessions 231
~~~

The first run gives two groups. In the second, the longest gap equals the threshold and the events stay together. Each group keeps the original source references. These two examples use separate fictional datasets.

## 2 · Tell a dropped sample from a counter wrap

In [CANBus Lab](https://github.com/sezercoder-bot/canbus-lab), use a C++17 compiler, Make and Python 3.10+. The simulation uses a fictional frame format and runs without hardware.

~~~sh
make simulate
./simulate cruise | python3 dashboard.py > cruise.html
./simulate gaps | python3 dashboard.py > gaps.html
python3 -m unittest test_drives
~~~

Open the two HTML files locally. The counter rolls over twice on the continuous drive. The interrupted drive omits 40 samples in two runs. The first surviving frames after those gaps occur at 13 and 44 seconds. In the Qt player, use **Kesintiye git** to jump between them.

For another missing-data example, run `node pressure.mjs 85 < samples-demo.jsonl` in [Linux System Monitor](https://github.com/sezercoder-bot/linux-system-monitor). The missing CPU value splits the streak. The memory observations still count.

## 3 · Compare two model runs before spending GPU time

Start in [Local AI Tools](https://github.com/sezercoder-bot/local-ai-tools) with the fictional answer files.

~~~sh
python3 scripts/replay_eval.py examples/eval.jsonl examples/baseline.jsonl examples/candidate.jsonl
~~~

The score rises from one to two. Reverse the last two arguments. The report lists the definition question as a regression and the process returns exit code 3. No running model is needed.

In [Local AI Benchmark](https://github.com/sezercoder-bot/local-ai-benchmark), use Node.js 20 or later to try a 6 GiB budget.

~~~sh
node frontier.mjs example.jsonl 6144
node frontier.mjs example.jsonl 3500
~~~

The example keeps `quick` at 6144 MiB. At 3500 MiB no measured candidate qualifies. The model with missing VRAM stays in the excluded list. To compare your own runs, record the same prompt suite, hardware, context size and repeat count for every candidate.
