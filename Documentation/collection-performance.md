# Phase 9 — shared performance and calibration

No comparative FPS result is established. Pack storage and decoded-image measurements remain unchanged; see the [release review](phase9-report.md). They exclude fallback textures, atlas padding, mipmaps, driver allocations, JVM objects and the integrated server.

## Calibration outcome

Hardware: Intel Core i7-6600U, Intel HD Graphics 520, graphics driver 31.0.101.2111. Legacy Java 1.8.0_51, 768 MiB maximum heap. Vanilla 1.8.9, 854x480, GUI scale 1, render distance 3, fancy graphics, all particles, mipmaps 0, VSync disabled, maximum-FPS slider 260, VBOs enabled. Existing Windows power plan was left unchanged. Fresh isolated offline armor fixture; fixed camera (8.5,4,3.5), yaw 0, pitch 6; clear daylight. No public-server automation.

The old calibration threw one combined `Screen changed` exception. Subsequent appender/closed-stream errors appeared during shutdown, not as evidence of a texture defect. Its log never recorded which guard failed; the historical cause remains unknown.

The revised `Tools/qa/Calibration.java` separately records screen class, Minecraft/display dimensions, active/visible status and player position every 500 ms. All **40 samples** in the short diagnostic passed: screen `none`, both sizes 854x480, active/visible true, position unchanged. This does not reproduce the old 120-second warm-up failure or prove stability over a full benchmark. No frame-rate statistic is derived from these state samples. [Raw calibration](evidence/phase9/calibration.csv) · [client excerpt](evidence/phase9/client-log-excerpt.txt).

PresentMon 2.6.1 console was obtained from its [official release](https://github.com/GameTechDev/PresentMon/releases/tag/v2.6.1); Windows reported a valid Authenticode signature. A 15-second process-filtered ETW capture was attempted with a dedicated session name. Windows rejected trace creation with **access denied**, requiring administrative privileges or Performance Log Users membership. No trace was recorded. No group membership, security policy or power settings were changed. [Raw error](evidence/phase9/presentmon.txt) · [machine-readable result and executable digest](evidence/phase9/summary.json).

PresentMon supports OpenGL, but its documentation notes reduced instrumentation for `Other` runtimes. Validate actual usable presentation intervals before selecting CSV columns or reporting results: [console reference](https://github.com/GameTechDev/PresentMon/blob/main/README-ConsoleApplication.md). Do not substitute empty/zero timing fields or Minecraft's displayed FPS counter.

| Requested runtime metric | Phase 9 result |
|---|---|
| Average FPS / median frame time / P99 / 1% low | Not measured; ETW capture denied |
| Resource reload time | Not measured under controlled conditions |
| Comparable process memory | Not measured; startup spot samples are not a comparison |
| Atlas dimensions | Vanilla calibration: 512x512; earlier pack logs: 8x8 and 16x16 512x512, 32x32 1024x512 |

Atlas observations are from different runs and are not a controlled memory benchmark. No ranking or FPS improvement is claimed.

## Exact foreground-session retry

1. Close public-server clients and overlays. Use the existing isolated offline **Armor studio** save, not an account/session requiring credentials. Keep a pristine copy for every trial. Record its SHA-256, Java executable/version, GPU driver, display resolution, Windows power mode and all options. Keep the laptop plugged in and the same background workload; suspend repository builds during measurements.
2. Have the owner launch the official PresentMon console in an elevated terminal, or arrange Performance Log Users membership through their administrator. This task does not change that membership. Keep the Minecraft window in the foreground without resizing, menus or camera input.
3. The short diagnostic can be launched with `python Tools/qa/calibrate.py --world "PATH_TO_OFFLINE_ARMOR_STUDIO"`. It requires the already-installed 1.8.9 client and a JDK providing `javac --release 8`. It prints the process ID and isolated output directory. It uses an offline test identity and copies, rather than modifies, the supplied save. Do not use this short diagnostic as the full benchmark harness.
4. During calibration, run `PresentMon-2.6.1-x64.exe --process_id PID --output_file calibration-present.csv --timed 15 --terminate_after_timed --no_console_stats --session_name RafayCalibration`. Confirm nonempty data belongs to the Java PID, contains meaningful intervals, and overlaps a stable active-world guard window. Check event loss, multiple swap chains and dropped-frame semantics. Retain raw output and CSV header. Stop if permissions, focus or interval validation fail.
5. After calibration passes, compare A vanilla, B 8x8, C 16x16, D 32x32, activating only one ZIP at a time. Use identical Java/heap/settings and fresh world copies; fix camera, time/weather, entities and loaded chunks. Warm for 120 seconds, then capture 90 seconds. Use five cycles in orders ABCD, BCDA, CDAB, DABC, ABCD. Reject any trial with focus/menu/size/camera changes or trace loss; retain rejection reasons and rerun that trial.
6. Record a full state guard for the entire capture. Measure reloads separately (three per edition, distinguish cold/warm cache) using client-thread start/completion timestamps. Read atlas dimensions from the corresponding log. Sample working set and private bytes at the same post-warm-up point, before reload. Do not equate working set with GPU memory.
7. For valid inter-presentation intervals: average FPS = interval count / summed seconds; median ms = interval median; P99 ms = nearest-rank 99th percentile; 1% low FPS = 1000 / mean ms of the slowest `ceil(N*0.01)` intervals. Specify whether dropped frames are included. Report each trial, median across trials and spread; retain CSVs, settings, hashes and rejected trials. Do not claim superiority where variation overlaps.

A successful foreground/permission calibration is still required before the lengthy four-way benchmark. This limitation does not block documentation, artifact integrity checks or owner visual review.


## Phase 10 permission check

A read-only check of the current Windows token returned `ElevatedAdministrator=false` and `PerformanceLogUsersEnabled=false`. This confirms the unmet permission requirement without rerunning the denied capture. No UAC prompt, group change or security-setting change was initiated. The earlier PresentMon error explicitly permits an elevated process; an owner-authorized elevated session should resolve trace creation, but successful OpenGL capture must still be demonstrated. No new FPS or other comparative runtime measurements were collected.

Owner steps to resolve this specific blocker:

1. Open **PowerShell → Run as administrator** yourself and approve the Windows UAC prompt only if you authorize this benchmark tool. Do not send credentials to the assistant. Do not change execution policy, disable security features or change group membership for this test.
2. In that elevated PowerShell, locate the already downloaded signed console and run this short permission-only probe:

   ```powershell
   $pm = Join-Path $env:TEMP 'PresentMon-2.6.1-x64.exe'
   Get-AuthenticodeSignature -LiteralPath $pm | Select-Object Status
   & $pm --no_csv --timed 2 --terminate_after_timed --no_console_stats --session_name RafayPermissionProbe
   ```

   Continue only if the signature is `Valid` and trace creation is not denied. If the file is absent, obtain the same console from the official release linked above. This probe does not collect a benchmark CSV or establish FPS; send back its success/error text.
3. Arrange a dedicated foreground session with the same power/settings/background workload. Launch the isolated calibration from the normal user terminal using `python Tools/qa/calibrate.py --world "PATH_TO_OFFLINE_ARMOR_STUDIO"`. Use its printed Java PID in the elevated PresentMon command from step 4 of the protocol above. Wait until the world is visible and the calibration window begins; keep Minecraft focused. Match capture timestamps to the guard window before accepting the calibration.
4. Only after valid presentation data is confirmed, run the full rotating four-way protocol above. Do not use the short diagnostic launcher as the long benchmark harness. Retain traces and corresponding state guards. If permission or focus still fails, report the exact error and stop that attempt.

If no elevated foreground session is available, the owner can explicitly approve release **without performance claims**. That decision is separate from artwork licensing, gameplay QA and publication authorization.

## Final owner decision

The owner explicitly accepts publication without comparative benchmark claims. No new measurements were collected and the recorded ETW blocker was not retried. Approved declaration: “Comparative FPS and frame-time performance were not independently measured. No FPS improvement or relative performance ranking is claimed.” This acceptance is separate from publication authorization.
