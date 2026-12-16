@echo off
rem Manual refresh - double-click to run the full pipeline in a VISIBLE window:
rem   1. sync + translate + deploy dispatch
rem   2. post the English digest to the Discord channels (dedup-safe:
rem      already-posted days are skipped, missing ones are backfilled)
title DailyInfo manual refresh
cd /d D:\dailyweb
echo === Manual refresh %date% %time% ===
npm run bot -- update
echo.
echo --- posting the digest to Discord ---
npm run discord-digest
echo.
echo === Done. Check the Discord channels. ===
pause
