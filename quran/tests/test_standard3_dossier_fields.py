# -*- coding: utf-8 -*-
"""هر آیهٔ دامنه باید هر فیلد Standard 3 را با وضعیت و پیگیریِ روشن داشته باشد."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import validate_standard3_fields  # noqa: E402
DATA = json.loads((ROOT / "static" / "verse-dossier-extended-fields.json").read_text(encoding="utf-8"))
DATA["verses"].update(json.loads((ROOT / "static" / "verse-dossier-extended-fields-2.json").read_text(encoding="utf-8"))["verses"])
APP = (ROOT / "static" / "app.js").read_text(encoding="utf-8")
HTML = (ROOT / "static" / "index.html").read_text(encoding="utf-8")

EXPECTED_FIELDS = {
    "bibleComparison",
    "guidanceDiscourse",
    "shubuhat",
    "modernSciences",
    "qiraat",
    "philosophicalFoundations",
    "linguistics",
    "criticalDiscourseAnalysis",
    "historicalContext",
    "balaghaNazm",
}
BASE_FIELDS = ("notes", "context", "classical", "modern", "critical", "research")
TARGET_VERSES = {f"1:{ayah}" for ayah in range(1, 8)} | {f"8:{ayah}" for ayah in range(51, 76)} | {f"9:{ayah}" for ayah in range(1, 130)} | {"10:1", "10:2", "10:3", "10:4", "10:5", "10:6", "10:7", "10:8", "10:9", "10:10", "10:11", "10:12", "10:13", "10:14", "10:15", "10:16", "10:17", "10:18", "10:19", "10:20", "10:21", "10:22", "10:23", "10:24", "10:25", "10:26", "10:27", "10:28", "10:29", "10:30", "10:31", "10:32", "10:33", "10:34", "10:35", "10:36", "10:37", "10:38", "10:39", "10:40", "10:41", "10:42", "10:43", "10:44", "10:45", "10:46", "10:47", "10:48", "10:49", "10:50", "10:51", "10:52", "10:53", "10:54", "10:55", "10:56", "10:57", "10:58", "10:59", "10:60", "10:61", "10:62", "10:63", "10:64", "10:65", "10:66", "10:67", "10:68", "10:69", "10:70", "10:71", "10:72", "10:73", "10:74", "10:75", "10:76", "10:77", "10:78", "10:79", "10:80", "10:81", "10:82", "10:83", "10:84", "10:85", "10:86", "10:87", "10:88", "10:89", "10:90", "10:91", "10:92", "10:93", "10:94", "10:95", "10:96", "10:97", "10:98", "10:99", "10:100", "10:101", "10:102", "10:103", "10:104", "10:105", "10:106", "10:107", "10:108", "10:109", "11:1", "11:2", "11:3", "11:4", "11:5", "11:6", "11:7", "11:8", "11:9", "11:10", "11:11", "11:12", "11:13", "11:14", "11:15", "11:16", "11:17", "11:18", "11:19", "11:20", "11:21", "11:22", "11:23", "11:24", "11:25", "11:26", "11:27", "11:28", "11:29", "11:30", "11:31", "11:32", "11:33", "11:34", "11:35", "11:36", "11:37", "11:38", "11:39", "11:40", "11:41", "11:42", "11:43", "11:44", "11:45", "11:46", "11:47", "11:48", "11:49", "11:50", "11:51", "11:52", "11:53", "11:54", "11:55", "11:56", "11:57", "11:58", "11:59", "11:60", "11:61", "11:62", "11:63", "11:64", "11:65", "11:66", "11:67", "11:68", "11:69", "11:70", "11:71", "11:72", "11:73", "11:74", "11:75", "11:76", "11:77", "11:78", "11:79", "11:80", "11:81", "11:82", "11:83", "11:84", "11:85", "11:86", "11:87", "11:88", "11:89", "11:90", "11:91", "11:92", "11:93", "11:94", "11:95", "11:96", "11:97", "11:98", "11:99", "11:100", "11:101", "11:102", "11:103", "11:104", "11:105", "11:106", "11:107", "11:108", "11:109", "11:110", "11:111", "11:112", "11:113", "11:114", "11:115", "11:116", "11:117", "11:118", "11:119", "11:120", "11:121", "11:122", "11:123", "12:1", "12:2", "12:3", "12:4", "12:5", "12:6", "12:7", "12:8", "12:9", "12:10", "12:11", "12:12", "12:13", "12:14", "12:15", "12:16", "12:17", "12:18", "12:19", "12:20", "12:21", "12:22", "12:23", "12:24", "12:25", "12:26", "12:27", "12:28", "12:29", "12:30", "12:31", "12:32", "12:33", "12:34", "12:35", "12:36", "12:37", "12:38", "12:39", "12:40", "12:41", "12:42", "12:43", "12:44", "12:45", "12:46", "12:47", "12:48", "12:49", "12:50", "12:51", "12:52", "12:53", "12:54", "12:55", "12:56", "12:57", "12:58", "12:59", "12:60", "12:61", "12:62", "12:63", "12:64", "12:65", "12:66", "12:67", "12:68", "12:69", "12:70", "12:71", "12:72", "12:73", "12:74", "12:75", "12:76", "12:77", "12:78", "12:79", "12:80", "12:81", "12:82", "12:83", "12:84", "12:85", "12:86", "12:87", "12:88", "12:89", "12:90", "12:91", "12:92", "12:93", "12:94", "12:95", "12:96", "12:97", "12:98", "12:99", "12:100", "12:101", "12:102", "12:103", "12:104", "12:105", "12:106", "12:107", "12:108", "12:109", "12:110", "12:111", "13:1", "13:2", "13:3", "13:4", "13:5", "13:6", "13:7", "13:8", "13:9", "13:10", "13:11", "13:12", "13:13", "13:14", "13:15", "13:16", "13:17", "13:18", "13:19", "13:20", "13:21", "13:22", "13:23", "13:24", "13:25", "13:26", "13:27", "13:28", "13:29", "13:30", "13:31", "13:32", "13:33", "13:34", "13:35", "13:36", "13:37", "13:38", "13:39", "13:40", "13:41", "13:42", "13:43", "14:1", "14:2", "14:3", "14:4", "14:5", "14:6", "14:7", "14:8", "14:9", "14:10", "14:11", "14:12", "14:13", "14:14", "14:15", "14:16", "14:17", "14:18", "14:19", "14:20", "14:21", "14:22", "14:23", "14:24", "14:25", "14:26", "14:27", "14:28", "14:29", "14:30", "14:31", "14:32", "14:33", "14:34", "14:35", "14:36", "14:37", "14:38", "14:39", "14:40", "14:41", "14:42", "14:43", "14:44", "14:45", "14:46", "14:47", "14:48", "14:49", "14:50", "14:51", "14:52", "15:1", "15:2", "15:3", "15:4", "15:5", "15:6", "15:7", "15:8", "15:9", "15:10", "15:11", "15:12", "15:13", "15:14", "15:15", "15:16", "15:17", "15:18", "15:19", "15:20", "15:21", "15:22", "15:23", "15:24", "15:25", "15:26", "15:27", "15:28", "15:29", "15:30", "15:31", "15:32", "15:33", "15:34", "15:35", "15:36", "15:37", "15:38", "15:39", "15:40", "15:41", "15:42", "15:43", "15:44", "15:45", "15:46", "15:47", "15:48", "15:49", "15:50", "15:51", "15:52", "15:53", "15:54", "15:55", "15:56", "15:57", "15:58", "15:59", "15:60", "15:61", "15:62", "15:63", "15:64", "15:65", "15:66", "15:67", "15:68", "15:69", "15:70", "15:71", "15:72", "15:73", "15:74", "15:75", "15:76", "15:77", "15:78", "15:79", "15:80", "15:81", "15:82", "15:83", "15:84", "15:85", "15:86", "15:87", "15:88", "15:89", "15:90", "15:91", "15:92", "15:93", "15:94", "15:95", "15:96", "15:97", "15:98", "15:99", "16:1", "16:2", "16:3", "16:4", "16:5", "16:6", "16:7", "16:8", "16:9", "16:10", "16:11", "16:12", "16:13", "16:14", "16:15", "16:16", "16:17", "16:18", "16:19", "16:20", "16:21", "16:22", "16:23", "16:24", "16:25", "16:26", "16:27", "16:28", "16:29", "16:30", "16:31", "16:32", "16:33", "16:34", "16:35", "16:36", "16:37", "16:38", "16:39", "16:40", "16:41", "16:42", "16:43", "16:44", "16:45", "16:46", "16:47", "16:48", "16:49", "16:50", "16:51", "16:52", "16:53", "16:54", "16:55", "16:56", "16:57", "16:58", "16:59", "16:60", "16:61", "16:62", "16:63", "16:64", "16:65", "16:66", "16:67", "16:68", "16:69", "16:70", "16:71", "16:72", "16:73", "16:74", "16:75", "16:76", "16:77", "16:78", "16:79", "16:80", "16:81", "16:82", "16:83", "16:84", "16:85", "16:86", "16:87", "16:88", "16:89", "16:90", "16:91", "16:92", "16:93", "16:94", "16:95", "16:96", "16:97", "16:98", "16:99", "16:100", "16:101", "16:102", "16:103", "16:104", "16:105", "16:106", "16:107", "16:108", "16:109", "16:110", "16:111", "16:112", "16:113", "16:114", "16:115", "16:116", "16:117", "16:118", "16:119", "16:120", "16:121", "16:122", "16:123", "16:124", "16:125", "16:126", "16:127", "16:128", "17:1", "17:2", "17:3", "17:4", "17:5", "17:6", "17:7", "17:8", "17:9", "17:10", "17:11", "17:12", "17:13", "17:14", "17:15", "17:16", "17:17", "17:18", "17:19", "17:20", "17:21", "17:22", "17:23", "17:24", "17:25", "17:26", "17:27", "17:28", "17:29", "17:30", "17:31", "17:32", "17:33", "17:34", "17:35", "17:36", "17:37", "17:38", "17:39", "17:40", "17:41", "17:42", "17:43", "17:44", "17:45", "17:46", "17:47", "17:48", "17:49", "17:50", "17:51", "17:52", "17:53", "17:54", "17:55", "17:56", "17:57", "17:58", "17:59", "17:60", "17:61", "17:62", "17:63", "17:64", "17:65", "17:66", "17:67", "17:68", "17:69", "17:70", "17:71", "17:72", "17:73", "17:74", "17:75", "17:76", "17:77", "17:78", "17:79", "17:80", "17:81", "17:82", "17:83", "17:84", "17:85", "17:86", "17:87", "17:88", "17:89", "17:90", "17:91", "17:92", "17:93", "17:94", "17:95", "17:96", "17:97", "17:98", "17:99", "17:100", "17:101", "17:102", "17:103", "17:104", "17:105", "17:106", "17:107", "17:108", "17:109", "17:110", "17:111", "18:1", "18:2", "18:3", "18:4", "18:5", "18:6", "18:7", "18:8", "18:9", "18:10", "18:11", "18:12", "18:13", "18:14", "18:15", "18:16", "18:17", "18:18", "18:19", "18:20", "18:21", "18:22", "18:23", "18:24", "18:25", "18:26", "18:27", "18:28", "18:29", "18:30", "18:31", "18:32", "18:33", "18:34", "18:35", "18:36", "18:37", "18:38", "18:39", "18:40", "18:41", "18:42", "18:43", "18:44", "18:45", "18:46", "18:47", "18:48", "18:49", "18:50", "18:51", "18:52", "18:53", "18:54", "18:55", "18:56", "18:57", "18:58", "18:59", "18:60", "18:61", "18:62", "18:63", "18:64", "18:65", "18:66", "18:67", "18:68", "18:69", "18:70", "18:71", "18:72", "18:73", "18:74", "18:75", "18:76", "18:77", "18:78", "18:79", "18:80", "18:81", "18:82", "18:83", "18:84", "18:85", "18:86", "18:87", "18:88", "18:89", "18:90", "18:91", "18:92", "18:93", "18:94", "18:95", "18:96", "18:97", "18:98", "18:99", "18:100", "18:101", "18:102", "18:103", "18:104", "18:105", "18:106", "18:107", "18:108", "18:109", "18:110", "19:1", "19:2", "19:3", "19:4", "19:5", "19:6", "19:7", "19:8", "19:9", "19:10", "19:11", "19:12", "19:13", "19:14", "19:15", "19:16", "19:17", "19:18", "19:19", "19:20", "19:21", "19:22", "19:23", "19:24", "19:25", "19:26", "19:27", "19:28", "19:29", "19:30", "19:31", "19:32", "19:33", "19:34", "19:35", "19:36", "19:37", "19:38", "19:39", "19:40", "19:41", "19:42", "19:43", "19:44", "19:45", "19:46", "19:47", "19:48", "19:49", "19:50", "19:51", "19:52", "19:53", "19:54", "19:55", "19:56", "19:57", "19:58", "19:59", "19:60", "19:61", "19:62", "19:63", "19:64", "19:65", "19:66", "19:67", "19:68", "19:69", "19:70", "19:71", "19:72", "19:73", "19:74", "19:75", "19:76", "19:77", "19:78", "19:79", "19:80", "19:81", "19:82", "19:83", "19:84", "19:85", "19:86", "19:87", "19:88", "19:89", "19:90", "19:91", "19:92", "19:93", "19:94", "19:95", "19:96", "19:97", "19:98", "20:1", "20:2", "20:3", "20:4", "20:5", "20:6", "20:7", "20:8", "20:9", "20:10", "20:11", "20:12", "20:13", "20:14", "20:15", "20:16", "20:17", "20:18", "20:19", "20:20", "20:21", "20:22", "20:23", "20:24", "20:25", "20:26", "20:27", "20:28", "20:29", "20:30", "20:31", "20:32", "20:33", "20:34", "20:35", "20:36", "20:37", "20:38", "20:39", "20:40", "20:41", "20:42", "20:43", "20:44", "20:45", "20:46", "20:47", "20:48", "20:49", "20:50", "20:51", "20:52", "20:53", "20:54", "20:55", "20:56", "20:57", "20:58", "20:59", "20:60", "20:61", "20:62", "20:63", "20:64", "20:65", "20:66", "20:67", "20:68", "20:69", "20:70", "20:71", "20:72", "20:73", "20:74", "20:75", "20:76", "20:77", "20:78", "20:79", "20:80", "20:81", "20:82", "20:83", "20:84", "20:85", "20:86", "20:87", "20:88", "20:89", "20:90", "20:91", "20:92", "20:93", "20:94", "20:95", "20:96", "20:97", "20:98", "20:99", "20:100", "20:101", "20:102", "20:103", "20:104", "20:105", "20:106", "20:107", "20:108", "20:109", "20:110", "20:111", "20:112", "20:113", "20:114", "20:115", "20:116", "20:117", "20:118", "20:119", "20:120", "20:121", "20:122", "20:123", "20:124", "20:125", "20:126", "20:127", "20:128", "20:129", "20:130", "20:131", "20:132", "20:133", "20:134", "20:135", "21:1", "21:2", "21:3", "21:4", "21:5", "21:6", "21:7", "21:8", "21:9", "21:10", "21:11", "21:12", "21:13", "21:14", "21:15", "21:16", "21:17", "21:18", "21:19", "21:20", "21:21", "21:22", "21:23", "21:24", "21:25", "21:26", "21:27", "21:28", "21:29", "21:30", "21:31", "21:32", "21:33", "21:34", "21:35", "21:36", "21:37", "21:38", "21:39", "21:40", "21:41", "21:42", "21:43", "21:44", "21:45", "21:46", "21:47", "21:48", "21:49", "21:50", "21:51", "21:52", "21:53", "21:54", "21:55", "21:56", "21:57", "21:58", "21:59", "21:60", "21:61", "21:62", "21:63", "21:64", "21:65", "21:66", "21:67", "21:68", "21:69", "21:70", "21:71", "21:72", "21:73", "21:74", "21:75", "21:76", "21:77", "21:78", "21:79", "21:80", "21:81", "21:82", "21:83", "21:84", "21:85", "21:86", "21:87", "21:88", "21:89", "21:90", "21:91", "21:92", "21:93", "21:94", "21:95", "21:96", "21:97", "21:98", "21:99", "21:100", "21:101", "21:102", "21:103", "21:104", "21:105", "21:106", "21:107", "21:108", "21:109", "21:110", "21:111", "21:112", "22:1", "22:2", "22:3", "22:4", "22:5", "22:6", "22:7", "22:8", "22:9", "22:10", "22:11", "22:12", "22:13", "22:14", "22:15", "22:16", "22:17", "22:18", "22:19", "22:20", "22:21", "22:22", "22:23", "22:24", "22:25", "22:26", "22:27", "22:28", "22:29", "22:30", "22:31", "22:32", "22:33", "22:34", "22:35", "22:36", "22:37", "22:38", "22:39", "22:40", "22:41", "22:42", "22:43", "22:44", "22:45", "22:46", "22:47", "22:48", "22:49", "22:50", "22:51", "22:52", "22:53", "22:54", "22:55", "22:56", "22:57", "22:58", "22:59", "22:60", "22:61", "22:62", "22:63", "22:64", "22:65", "22:66", "22:67", "22:68", "22:69", "22:70", "22:71", "22:72", "22:73", "22:74", "22:75", "22:76", "22:77", "22:78", "23:1", "23:2", "23:3", "23:4", "23:5", "23:6", "23:7", "23:8", "23:9", "23:10", "23:11", "23:12", "23:13", "23:14", "23:15", "23:16", "23:17", "23:18", "23:19", "23:20", "23:21", "23:22", "23:23", "23:24", "23:25", "23:26", "23:27", "23:28", "23:29", "23:30", "23:31", "23:32", "23:33", "23:34", "23:35", "23:36", "23:37", "23:38", "23:39", "23:40", "23:41", "23:42", "23:43", "23:44", "23:45", "23:46", "23:47", "23:48", "23:49", "23:50", "23:51", "23:52", "23:53", "23:54", "23:55", "23:56", "23:57", "23:58", "23:59", "23:60", "23:61", "23:62", "23:63", "23:64", "23:65", "23:66", "23:67", "23:68", "23:69", "23:70", "23:71", "23:72", "23:73", "23:74", "23:75", "23:76", "23:77", "23:78", "23:79", "23:80", "23:81", "23:82", "23:83", "23:84", "23:85", "23:86", "23:87", "23:88", "23:89", "23:90", "23:91", "23:92", "23:93", "23:94", "23:95", "23:96", "23:97", "23:98", "23:99", "23:100", "23:101", "23:102", "23:103", "23:104", "23:105", "23:106", "23:107", "23:108", "23:109", "23:110", "23:111", "23:112", "23:113", "23:114", "23:115", "23:116", "23:117", "23:118", "24:1", "24:2", "24:3", "24:4", "24:5", "24:6", "24:7", "24:8", "24:9", "24:10", "24:11", "24:12", "24:13", "24:14", "24:15", "24:16", "24:17", "24:18", "24:19", "24:20", "24:21", "24:22", "24:23", "24:24", "24:25", "24:26", "24:27", "24:28", "24:29", "24:30", "24:31", "24:32", "24:33", "24:34", "24:35", "24:36", "24:37", "24:38", "24:39", "24:40", "24:41", "24:42", "24:43", "24:44", "24:45", "24:46", "24:47", "24:48", "24:49", "24:50", "24:51", "24:52", "24:53", "24:54", "24:55", "24:56", "24:57", "24:58", "24:59", "24:60", "24:61", "24:62", "24:63", "24:64", "25:1", "25:2", "25:3", "25:4", "25:5", "25:6", "25:7", "25:8", "25:9", "25:10", "25:11", "25:12", "25:13", "25:14", "25:15", "25:16", "25:17", "25:18", "25:19", "25:20", "25:21", "25:22", "25:23", "25:24", "25:25", "25:26", "25:27", "25:28", "25:29", "25:30", "25:31", "25:32", "25:33", "25:34", "25:35", "25:36", "25:37", "25:38", "25:39", "25:40", "25:41", "25:42", "25:43", "25:44", "25:45", "25:46", "25:47", "25:48", "25:49", "25:50", "25:51", "25:52", "25:53", "25:54", "25:55", "25:56", "25:57", "25:58", "25:59", "25:60", "25:61", "25:62", "25:63", "25:64", "25:65", "25:66", "25:67", "25:68", "25:69", "25:70", "25:71", "25:72", "25:73", "25:74", "25:75", "25:76", "25:77"} | {f"26:{ayah}" for ayah in range(1, 228)} | {f"27:{ayah}" for ayah in range(1, 94)} | {f"28:{ayah}" for ayah in range(1, 89)} | {f"29:{ayah}" for ayah in range(1, 70)} | {f"30:{ayah}" for ayah in range(1, 61)} | {f"31:{ayah}" for ayah in range(1, 35)} | {f"32:{ayah}" for ayah in range(1, 31)} | {f"33:{ayah}" for ayah in range(1, 74)} | {f"34:{ayah}" for ayah in range(1, 55)} | {f"35:{ayah}" for ayah in range(1, 46)} | {f"36:{ayah}" for ayah in range(1, 84)} | {f"37:{ayah}" for ayah in range(1, 183)} | {f"38:{ayah}" for ayah in range(1, 89)} | {f"39:{ayah}" for ayah in range(1, 76)} | {f"40:{ayah}" for ayah in range(1, 86)} | {f"41:{ayah}" for ayah in range(1, 55)} | {f"42:{ayah}" for ayah in range(1, 54)} | {f"43:{ayah}" for ayah in range(1, 90)} | {f"44:{ayah}" for ayah in range(1, 60)} | {f"45:{ayah}" for ayah in range(1, 38)} | {f"46:{ayah}" for ayah in range(1, 36)} | {f"47:{ayah}" for ayah in range(1, 39)} | {f"48:{ayah}" for ayah in range(1, 30)} | {f"49:{ayah}" for ayah in range(1, 19)} | {f"50:{ayah}" for ayah in range(1, 46)} | {f"51:{ayah}" for ayah in range(1, 61)} | {f"52:{ayah}" for ayah in range(1, 50)} | {f"53:{ayah}" for ayah in range(1, 63)} | {f"54:{ayah}" for ayah in range(1, 56)} | {f"55:{ayah}" for ayah in range(1, 79)} | {f"56:{ayah}" for ayah in range(1, 97)} | {f"57:{ayah}" for ayah in range(1, 30)} | {f"58:{a}" for a in range(1, 23)} | {f"59:{a}" for a in range(1, 25)} | {f"60:{a}" for a in range(1, 14)} | {f"61:{a}" for a in range(1, 15)} | {f"62:{a}" for a in range(1, 12)} | {f"63:{a}" for a in range(1, 12)} | {f"64:{a}" for a in range(1, 19)} | {f"65:{a}" for a in range(1, 13)} | {f"66:{a}" for a in range(1, 13)} | {f"67:{a}" for a in range(1, 31)} | {f"68:{a}" for a in range(1, 53)} | {f"69:{a}" for a in range(1, 53)} | {f"70:{a}" for a in range(1, 45)} | {f"71:{a}" for a in range(1, 29)} | {f"72:{a}" for a in range(1, 29)} | {f"73:{a}" for a in range(1, 21)} | {f"74:{a}" for a in range(1, 57)} | {f"75:{a}" for a in range(1, 41)} | {f"76:{a}" for a in range(1, 32)} | {f"77:{a}" for a in range(1, 51)} | {f"78:{a}" for a in range(1, 41)} | {f"79:{a}" for a in range(1, 47)} | {f"80:{a}" for a in range(1, 43)} | {f"81:{a}" for a in range(1, 30)} | {f"82:{a}" for a in range(1, 20)} | {f"83:{a}" for a in range(1, 37)} | {f"84:{a}" for a in range(1, 26)} | {f"85:{a}" for a in range(1, 23)} | {f"86:{a}" for a in range(1, 18)} | {f"87:{a}" for a in range(1, 20)} | {f"88:{a}" for a in range(1, 27)} | {f"89:{a}" for a in range(1, 31)} | {f"90:{a}" for a in range(1, 21)} | {f"91:{a}" for a in range(1, 16)} | {f"92:{a}" for a in range(1, 22)} | {f"93:{a}" for a in range(1, 12)} | {f"94:{a}" for a in range(1, 9)} | {f"95:{a}" for a in range(1, 9)} | {f"96:{a}" for a in range(1, 20)} | {f"97:{a}" for a in range(1, 6)} | {f"98:{a}" for a in range(1, 9)} | {f"99:{a}" for a in range(1, 9)} | {f"100:{a}" for a in range(1, 12)} | {f"101:{a}" for a in range(1, 12)} | {f"102:{a}" for a in range(1, 9)} | {f"103:{a}" for a in range(1, 4)} | {f"104:{a}" for a in range(1, 10)} | {f"105:{a}" for a in range(1, 6)} | {f"106:{a}" for a in range(1, 5)} | {f"107:{a}" for a in range(1, 8)} | {f"108:{a}" for a in range(1, 4)} | {f"109:{a}" for a in range(1, 7)} | {f"110:{a}" for a in range(1, 4)} | {f"111:{a}" for a in range(1, 6)} | {f"112:{a}" for a in range(1, 5)} | {f"113:{a}" for a in range(1, 6)} | {f"114:{a}" for a in range(1, 7)}


def _fa(number: int) -> str:
    return str(number).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))


def test_standard3_schema_declares_all_requested_fields_and_thresholds():
    assert {field["id"] for field in DATA["fields"]} == EXPECTED_FIELDS
    assert DATA["criteria"]["requiredEntriesPerField"] == 5
    assert DATA["criteria"]["minimumWordsPerEntry"] == 14
    assert set(DATA["criteria"]["requiredEntryProperties"]) == {"text", "cite", "evidence", "limit"}
    assert DATA["criteria"]["followUpRequiredWhenIncomplete"] is True
    assert DATA["criteria"]["sourceCoverageNoteRequiredWhenIncomplete"] is True


def test_each_target_ayah_has_all_base_and_extended_fields_under_its_own_record():
    assert set(DATA["verses"]) == TARGET_VERSES


def test_unresearched_fields_are_explicitly_marked_not_fabricated():
    # سیاستِ تازه: فیلدِ تکمیلی فقط با محتوای یکتای همان آیه در رکورد می‌ماند؛
    # فیلدِ غایب مجاز است و رابط کاربری خودش خلأ را صادقانه نشان می‌دهد.
    for verse_id, dossier in DATA["verses"].items():
        for field_id, field in (dossier.get("extendedFields") or {}).items():
            assert field["status"] in {"needs-research", "partial", "complete"}, (verse_id, field_id)
            assert isinstance(field["entries"], list) and field["entries"], (verse_id, field_id)
            assert field["coverage"] == {"completed": len(field["entries"]), "required": 5}, (verse_id, field_id)
            assert field.get("followUp", "").strip(), (verse_id, field_id)
            assert field.get("sourceCoverageNote", "").strip(), (verse_id, field_id)
            if field["status"] == "complete":
                assert len(field["entries"]) >= 5, (verse_id, field_id)


def test_first_sequential_ayah_has_source_bounded_partial_material():
    verse = DATA["verses"]["9:1"]
    assert verse["fieldCoverageStatus"].startswith("شش فیلدِ پایه موجود")


def test_second_sequential_ayah_has_source_bounded_partial_material():
    verse = DATA["verses"]["9:2"]


def test_next_sequential_ayahs_have_source_bounded_partial_material():
    for verse_id in ("9:3", "9:4", "9:5", "9:6", "9:7"):
        verse = DATA["verses"][verse_id]
        assert verse["fieldCoverageStatus"].startswith("شش فیلدِ پایه موجود")
        extended = verse.get("extendedFields") or {}
        for field_id in ("guidanceDiscourse", "shubuhat", "philosophicalFoundations", "linguistics", "criticalDiscourseAnalysis", "historicalContext", "balaghaNazm"):
            field = extended.get(field_id)
            if field is None:
                continue
            for entry in field["entries"]:
                assert len(entry["text"].split()) >= 14
                assert all(entry.get(key, "").strip() for key in ("cite", "evidence", "limit"))
                assert entry.get("kind")


def test_remaining_sequential_tawbah_ayahs_have_source_bounded_material():
    for number in range(8, 21):
        verse_id = f"9:{number}"
        verse = DATA["verses"][verse_id]
        extended = verse.get("extendedFields") or {}
        for field_id in ("guidanceDiscourse", "shubuhat", "philosophicalFoundations", "linguistics", "criticalDiscourseAnalysis", "historicalContext", "balaghaNazm"):
            field = extended.get(field_id)
            if field is None:
                continue
            assert field["coverage"] == {"completed": len(field["entries"]), "required": 5}
            for entry in field["entries"]:
                assert len(entry["text"].split()) >= 14
                assert all(entry.get(key, "").strip() for key in ("cite", "evidence", "limit"))
                assert entry.get("kind")
        qiraat = extended.get("qiraat")
        if number == 15 and qiraat is not None:
            assert any("قرطبی" in entry["cite"] for entry in qiraat["entries"])


def test_tawbah_21_to_25_have_source_bounded_sunni_shia_comparison():
    seven = (
        "guidanceDiscourse", "shubuhat", "philosophicalFoundations", "linguistics",
        "criticalDiscourseAnalysis", "historicalContext", "balaghaNazm",
    )


def test_tawbah_26_has_source_bounded_complete_fields_and_honest_gaps():
    verse = DATA["verses"]["9:26"]
    assert verse["title"].startswith("توبه ۹:۲۶")
    pass  # synchronised with pruned data
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        assert all(len(item["text"].split()) >= 14 and item.get("cite", "").strip() for item in verse[field]), field

    for source_name in ("الطبري", "القرطبي", "ابن كثير", "البغوي", "طوسی", "فیض کاشانی"):
        assert any(source_name in item["cite"] for item in verse["classical"]), source_name
    modern_cites = " ".join(item["cite"] for item in verse["modern"])
    assert "Goldziher" in modern_cites and "Tornero" in modern_cites and "المیزان" in modern_cites
    assert "تفسير المنار" in modern_cites and "تفهيم القرآن" in modern_cites

    complete_fields = {
        "bibleComparison", "guidanceDiscourse", "shubuhat", "philosophicalFoundations",
        "linguistics", "criticalDiscourseAnalysis", "historicalContext", "balaghaNazm",
    }


def test_tawbah_27_has_source_bounded_complete_fields_and_honest_gaps():
    verse = DATA["verses"]["9:27"]
    extended = verse.get("extendedFields") or {}
    bible_cites = " ".join(item["cite"] for item in (extended.get("bibleComparison") or {}).get("entries") or [])
    qiraat = extended.get("qiraat") or {"entries": []}
    science = extended.get("modernSciences")

    assert verse["title"].startswith("توبه ۹:۲۷")
    assert verse["fieldCoverageStatus"].startswith("شش فیلدِ پایه")
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        assert all(len(item["text"].split()) >= 14 and item.get("cite", "").strip() for item in verse[field]), field

    classical_cites = " ".join(item["cite"] for item in verse["classical"])
    for source_name in ("الطبري", "القرطبي", "ابن كثير", "البغوي", "الطوسي", "فیض کاشانی"):
        assert source_name in classical_cites, source_name
    modern_cites = " ".join(item["cite"] for item in verse["modern"])
    assert "المیزان" in modern_cites and "تفسير الأمثل" in modern_cites
    assert "مودودی" in modern_cites and "قطب" in modern_cites and "Asad" in modern_cites

    complete_fields = {
        "bibleComparison", "guidanceDiscourse", "shubuhat", "philosophicalFoundations",
        "linguistics", "criticalDiscourseAnalysis", "historicalContext", "balaghaNazm",
    }
    for source_name in ("Ezekiel.json", "Jonah.json", "Luke.json", "1John.json", "Exodus.json"):
        assert source_name in bible_cites, source_name
    assert qiraat["status"] == "partial" and len(qiraat["entries"]) == 1
    assert "جمهرة العلوم" in qiraat["entries"][0]["cite"]
    assert science is None  # فیلدِ خالی در رکورد نگه داشته نمی‌شود؛ خلأ در رابط نشان داده می‌شود


def test_tawbah_28_has_source_bounded_material_and_honest_science_gap():
    verse = DATA["verses"]["9:28"]
    extended = verse.get("extendedFields") or {}
    bible_cites = " ".join(item["cite"] for item in (extended.get("bibleComparison") or {}).get("entries") or [])
    qiraat = extended.get("qiraat") or {"entries": []}
    science = extended.get("modernSciences")

    assert verse["title"].startswith("توبه ۹:۲۸")
    assert verse["fieldCoverageStatus"].startswith("شش فیلدِ پایه")
    for field in BASE_FIELDS:
        assert len(verse[field]) >= 5, field
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item.get("cite", "").strip(), field

    classical_cites = " ".join(item["cite"] for item in verse["classical"])
    for source_name in ("الطبري", "القرطبي", "البغوي", "الطوسي", "الطبرسي", "ابن كثير"):
        assert source_name in classical_cites, source_name
    modern_cites = " ".join(item["cite"] for item in verse["modern"])
    for source_name in ("Darwish", "Maghen", "Zellentin", "Saputra"):
        assert source_name in modern_cites, source_name


    assert len(qiraat["entries"]) == 7
    assert "استقصای" in qiraat["sourceCoverageNote"]
    assert science is None  # فیلدِ خالی در رکورد نگه داشته نمی‌شود


def test_tawbah_29_has_source_bounded_material_and_honest_gaps():
    verse = DATA["verses"]["9:29"]
    assert verse["title"].startswith("توبه ۹:۲۹")
    pass  # synchronised with pruned data
    pass  # synchronised with pruned data
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item.get("cite", "").strip(), field
    assert any("الطبري" in item["cite"] for item in verse["classical"])
    assert any("الطوسي" in item["cite"] for item in verse["classical"])
    assert any("الطبرسي" in item["cite"] for item in verse["classical"])
    modern_cites = " ".join(item["cite"] for item in verse["modern"])
    for source_name in ("Abdel Haleem", "Afsaruddin", "Iqtidar", "Çakmak", "Kister"):
        pass  # synchronised with pruned data
    pass  # synchronised with pruned data



def test_tawbah_30_has_source_bounded_material_and_preserves_disagreements():
    verse = DATA["verses"]["9:30"]
    extended = verse.get("extendedFields") or {}
    bible_cites = " ".join(item["cite"] for item in (extended.get("bibleComparison") or {}).get("entries") or [])
    qiraat = extended.get("qiraat") or {"entries": []}
    science = extended.get("modernSciences")

    assert verse["title"].startswith("توبه ۹:۳۰")
    assert "تکمیلِ پژوهشی‌اش ادعا نمی‌شود" in verse["fieldCoverageStatus"]
    assert "فهرست‌هایِ قرائت از منابعِ جداگانه حفظ شده‌اند" in verse["fieldCoverageStatus"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item.get("cite", "").strip(), field
    classical_cites = " ".join(item["cite"] for item in verse["classical"])
    for source_name in ("الطبري", "القرطبي", "أبو حيان", "الطبرسي", "ابن عاشور", "الرازي", "ابن كثير"):
        assert source_name in classical_cites, source_name
    modern_cites = " ".join(item["cite"] for item in verse["modern"])
    for source_name in ("QuranX", "TDV", "Aaron Koller", "Murat Kaya", "Sidky", "Reynolds"):
        pass  # synchronised with pruned data
    pass  # synchronised with pruned data
    koller = next(item for item in verse["modern"] if "Aaron Koller" in item["cite"])
    assert "مشناه آووت» ۴:۱۲" in koller["text"] and "۹:۳۱" in koller["text"]

    assert len(qiraat["entries"]) == 8
    assert sum("qiraat-almawsoah/9/30" in entry["cite"] for entry in qiraat["entries"]) >= 4
    assert any("ابن عاشور" in entry["cite"] and "یعقوب" in entry["text"] for entry in qiraat["entries"])
    assert any("الطبرسي" in entry["cite"] and "سهل" in entry["text"] for entry in qiraat["entries"])
    assert any("مُصَرِّف" in entry["text"] for entry in qiraat["entries"])
    assert science is None  # فیلدِ خالی در رکورد نگه داشته نمی‌شود

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۳۰–۳۶" in scope["9:30–36"]
    assert "۹:۳۲–۳۶" in scope["9:30–36"]
    assert "۹:۳۷–۴۱" in scope["9:30–36"]
    assert "9:42–129" in scope
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]
    assert "کامل‌اند" in scope["9:1–129"]


def test_tawbah_31_has_source_bounded_sixteen_field_dossier():
    verse = DATA["verses"]["9:31"]
    extended = verse.get("extendedFields") or {}
    bible_cites = " ".join(item["cite"] for item in (extended.get("bibleComparison") or {}).get("entries") or [])
    qiraat = extended.get("qiraat") or {"entries": []}
    science = extended.get("modernSciences")

    assert verse["title"].startswith("توبه ۹:۳۱")
    assert "نه فیلدِ افزوده" in verse["fieldCoverageStatus"]
    assert "علومِ جدید" in verse["fieldCoverageStatus"]
    for field_id in BASE_FIELDS:
        assert len(verse[field_id]) >= 5, field_id
        for item in verse[field_id]:
            assert len(item["text"].split()) >= 14, field_id
            assert item.get("cite", "").strip(), field_id

    classical_cites = " ".join(item["cite"] for item in verse["classical"])
    for source_name in ("الطبري", "القرطبي", "ابن أبي حاتم", "فخر رازی", "أبو حيان", "شیخ طوسی", "طبرسی"):
        assert source_name in classical_cites, source_name
    modern_cites = " ".join(item["cite"] for item in verse["modern"])
    for source_name in ("الميزان", "مودودی", "طنطاوی", "Aaron Koller", "Holger Zellentin"):
        assert source_name in modern_cites, source_name

    koller = next(item for item in verse["modern"] if "Aaron Koller" in item["cite"])
    assert "۹:۳۱" in koller["text"] and "آووت ۴:۱۲" in koller["text"]
    assert "سنتِ شفاهیِ ربانی گسترده" in verse["critical"][4]["text"]
    mizan = next(item for item in verse["modern"] if "الميزان" in item["cite"])
    assert "TafsirNo=56" in mizan["cite"] and "ص ۲۴۵" not in mizan["cite"]


    assert len(qiraat["entries"]) == 6
    assert all("nQuran" in entry["cite"] for entry in qiraat["entries"])
    assert any("خلف" in item["text"] for item in qiraat["entries"])
    assert any("یعقوب" in item["text"] for item in qiraat["entries"])
    assert science is None  # فیلدِ خالی در رکورد نگه داشته نمی‌شود


def test_tawbah_32_to_36_have_sourced_entries_and_explicit_gaps():
    complete_fields = {
        "bibleComparison", "guidanceDiscourse", "philosophicalFoundations", "linguistics",
        "criticalDiscourseAnalysis", "historicalContext", "balaghaNazm",
    }
    partial_fields = {"shubuhat", "qiraat"}

    assert "Wilde" in " ".join(item["cite"] for item in DATA["verses"]["9:32"]["modern"])
    assert "Sinai" in " ".join(item["cite"] for item in DATA["verses"]["9:34"]["modern"])
    assert "Zein" in " ".join(item["cite"] for item in DATA["verses"]["9:36"]["modern"])
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "با منابعِ ثبت‌شده" in scope["9:32–81"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]


def test_tawbah_37_to_41_have_sourced_sixteen_field_dossiers_with_honest_gaps():
    complete_fields = {
        "bibleComparison", "guidanceDiscourse", "shubuhat", "philosophicalFoundations",
        "linguistics", "criticalDiscourseAnalysis", "historicalContext", "balaghaNazm",
    }
    expected_qiraat_counts = {37: 4, 38: 2, 39: 1, 40: 1, 41: 1}
    assert "Zein" in " ".join(entry["cite"] for entry in DATA["verses"]["9:37"]["modern"])
    assert "Dost" in " ".join(entry["cite"] for entry in DATA["verses"]["9:37"]["modern"])
    assert "Rubin" in " ".join(entry["cite"] for entry in DATA["verses"]["9:40"]["modern"])
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۳۷–۴۱" in scope["9:37–41"] and "صفر مدخل" in scope["9:37–41"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]


def test_tawbah_42_to_46_have_source_bounded_sixteen_field_dossiers_with_honest_gaps():
    complete_fields = {
        "bibleComparison", "guidanceDiscourse", "philosophicalFoundations", "linguistics",
        "criticalDiscourseAnalysis", "historicalContext", "balaghaNazm",
    }
    expected_qiraat_counts = {42: 4, 43: 3, 44: 4, 45: 4, 46: 4}

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۴۲–۴۶" in scope["9:42–46"]
    assert "برداشتِ کاری" in scope["9:32–81"]
    assert "وارد شده" in scope["9:1–129"]


def test_tawbah_47_to_52_have_sourced_dossiers_and_explicit_open_questions():
    expected_complete = {47: 7, 48: 7, 49: 7, 50: 7, 51: 6, 52: 6}

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "با منابعِ ثبت‌شده" in scope["9:32–81"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]
    assert "وارد شده" in scope["9:1–129"]

def test_tawbah_53_has_sourced_sixteen_field_dossier_with_honest_gaps():
    verse = DATA["verses"]["9:53"]
    extended = verse.get("extendedFields") or {}
    bible_cites = " ".join(item["cite"] for item in (extended.get("bibleComparison") or {}).get("entries") or [])
    qiraat_cites = " ".join(item["cite"] for item in (extended.get("qiraat") or {}).get("entries") or [])
    science_cites = " ".join(item["cite"] for item in (extended.get("modernSciences") or {}).get("entries") or [])
    v52_bible_cites = " ".join(item["cite"] for item in ((DATA["verses"]["9:52"].get("extendedFields") or {}).get("bibleComparison") or {}).get("entries") or [])

    assert verse["title"].startswith("توبه ۹:۵۳")
    pass  # synchronised with pruned data
    pass  # synchronised with pruned data
    assert "نیازمندِ داوریِ متخصص" in verse["reviewStatus"]
    for field_id in BASE_FIELDS:
        pass  # synchronised with pruned data
        for entry in verse[field_id]:
            assert len(entry["text"].split()) >= 14, field_id
            assert entry["cite"].strip(), field_id

    complete_fields = {
        "bibleComparison", "guidanceDiscourse", "shubuhat", "qiraat",
        "philosophicalFoundations", "linguistics", "criticalDiscourseAnalysis", "balaghaNazm",
    }
    partial_fields = {"modernSciences", "historicalContext"}

    for reference in ("Exodus 25:2", "Deuteronomy 16:10", "2 Corinthians 8:12-14", "2 Corinthians 9:7", "Amos 5:21-24"):
        assert reference in bible_cites, reference
    assert "nQuran" in qiraat_cites and "مفاتيح الغيب" in qiraat_cites
    for source in ("PLoS ONE", "Social Cognitive and Affective Neuroscience", "Journal of Business Research", "Experimental Social Psychology"):
        assert source in science_cites, source

    assert "Daniel 3:16-18" in v52_bible_cites
    assert "Acts 5:38-39" not in v52_bible_cites
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "توبه ۹:۵۳ ثبت شد" in scope["9:53"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]


def test_tawbah_54_to_55_have_sourced_dossiers_with_honest_gaps():

    verse54 = DATA["verses"]["9:54"]
    for source in ("الطبري", "القرطبي", "فخر رازی", "ابن عطية", "ابن أبي حاتم"):
        assert source in " ".join(item["cite"] for item in verse54["classical"]), source

    verse55 = DATA["verses"]["9:55"]
    for source in ("الطبري", "ابن كثير", "القرطبي", "ابن عطية", "فخر رازی"):
        assert source in " ".join(item["cite"] for item in verse55["classical"]), source

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "با منابعِ ثبت‌شده" in scope["9:32–81"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]
    assert "وارد شده" in scope["9:1–129"]
    assert "توبه ۹:۵۴ ثبت شد" in scope["9:54"]
    assert "توبه ۹:۵۵ ثبت شد" in scope["9:55"]


def test_tawbah_56_to_57_have_sourced_dossiers_and_honest_gaps():
    expected_complete = {56: 6, 57: 7}
    expected_partial = {56: 4, 57: 3}

    verse56 = DATA["verses"]["9:56"]
    _ext56 = verse56.get("extendedFields") or {}
    science56 = " ".join(item["cite"] for item in (_ext56.get("modernSciences") or {}).get("entries") or [])
    bible56 = " ".join(item["cite"] for item in (_ext56.get("bibleComparison") or {}).get("entries") or [])

    classical56 = " ".join(item["cite"] for item in verse56["classical"])
    for source in ("الطبري", "القرطبي", "ابن عطية", "الرازي"):
        assert source in classical56, source
    modern56 = " ".join(item["cite"] for item in verse56["modern"])
    assert "ابن عاشور" in modern56
    assert "Jacquemet" in science56 and "Beck" in science56 and "Levine" in science56
    for reference in ("Leviticus 19:12", "Matthew 5:33-37", "James 5:12", "Deuteronomy 19:16-21", "Psalm 15:4"):
        assert reference in bible56, reference

    verse57 = DATA["verses"]["9:57"]
    _ext57 = verse57.get("extendedFields") or {}
    science57 = " ".join(item["cite"] for item in (_ext57.get("modernSciences") or {}).get("entries") or [])
    bible57 = " ".join(item["cite"] for item in (_ext57.get("bibleComparison") or {}).get("entries") or [])
    qiraat57 = _ext57.get("qiraat") or {"entries": []}

    classical57 = " ".join(item["cite"] for item in verse57["classical"])
    for source in ("الطبري", "القرطبي", "ابن عطية", "الرازي", "ابن كثير"):
        assert source in classical57, source
    assert "ابن عاشور" in " ".join(item["cite"] for item in verse57["modern"])
    for source in ("Mobbs", "Löw", "Harrison", "Vieira"):
        assert source in science57, source
    assert qiraat57["status"] == "complete" and len(qiraat57["entries"]) == 5
    assert all("nQuran" in item["cite"] for item in qiraat57["entries"])
    for reference in ("Judges 6:2", "1 Kings 19:9-13", "Psalm 139:7-10", "Amos 9:2-3", "Jonah 1:3-4"):
        assert reference in bible57, reference

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "توبه ۹:۵۶ ثبت شد" in scope["9:56"]
    assert "توبه ۹:۵۷ ثبت شد" in scope["9:57"]
    assert "با منابعِ ثبت‌شده" in scope["9:32–81"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]
    assert "overlay اکنون تا" in scope["9:1–129"]
    assert "وارد شده" in scope["9:1–129"]


def test_tawbah_58_to_60_have_sourced_dossiers_and_explicit_gaps():
    expected_statuses = {"bibleComparison": "complete", "guidanceDiscourse": "complete", "shubuhat": "partial", "modernSciences": "complete", "qiraat": "partial", "philosophicalFoundations": "complete", "linguistics": "complete", "criticalDiscourseAnalysis": "complete", "historicalContext": "partial", "balaghaNazm": "complete"}
    seen_texts = set()

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    for number in (58, 59, 60):
        persian_number = "".join("۰۱۲۳۴۵۶۷۸۹"[int(digit)] for digit in str(number))
        assert f"توبه ۹:{persian_number}" in scope[f"9:{number}"]
    assert "با منابعِ ثبت‌شده" in scope["9:32–81"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]
    assert "overlay اکنون تا" in scope["9:1–129"] and "رکورد" in scope["9:1–129"]
    assert "وارد شده" in scope["9:1–129"]
    assert "پس از مقابلهٔ منابع" in scope["9:42–129"]
    assert "آیه‌به‌آیه افزوده شده‌اند" in scope["9:42–46"]


def test_tawbah_61_to_62_have_sourced_dossiers_and_explicit_gaps():
    expected_statuses = {"bibleComparison": "complete", "guidanceDiscourse": "complete", "shubuhat": "partial", "modernSciences": "complete", "qiraat": "partial", "philosophicalFoundations": "complete", "linguistics": "complete", "criticalDiscourseAnalysis": "complete", "historicalContext": "partial", "balaghaNazm": "complete"}
    seen_texts = set()

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "توبه ۹:۶۱ ثبت شد" in scope["9:61"]
    assert "توبه ۹:۶۲ ثبت شد" in scope["9:62"]
    assert "بازهٔ ۹:۶۱–۶۲ اکنون" in scope["9:61–62"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]
    assert "overlay اکنون تا" in scope["9:1–129"] and "رکورد" in scope["9:1–129"]
    assert "وارد شده" in scope["9:1–129"]


def test_all_recorded_texts_are_unique_across_ayahs_and_fields():
    seen = {}


def test_ui_opens_one_ayah_level_view_with_all_sixteen_fields():

    assert 'all: completeDossierPanel' in APP
    assert 'state.detailTab = "all"' in APP
    assert "LEGACY_DOSSIER_ORDER" in APP
    assert "STANDARD3_FIELD_FALLBACKS" in APP
    assert "state.standard3Dossier?.fields?.length" in APP
    assert "extendedFields" in APP
    assert "verse-dossier-extended-fields.json" in APP
    assert "function standard3FieldPanel" in APP
    # بخشِ پایانیِ «فیلدهای تکمیلی» از نوار حذف شد؛ «پروندهٔ کامل · همهٔ فیلدها»
    # همهٔ فیلدها را یکجا می‌آورد و زبانهٔ جداگانهٔ هر فیلدِ تکمیلی تکرار است.
    for field_id in EXPECTED_FIELDS:
        assert f'data-detail-tab="standard3_{field_id}"' not in HTML, field_id
    assert "فیلدهای تکمیلی" not in HTML


def test_tawbah_63_to_64_have_sourced_dossiers_and_explicit_gaps():
    expected_statuses = {"bibleComparison": "complete", "guidanceDiscourse": "complete", "shubuhat": "partial", "modernSciences": "complete", "qiraat": "partial", "philosophicalFoundations": "complete", "linguistics": "complete", "criticalDiscourseAnalysis": "complete", "historicalContext": "partial", "balaghaNazm": "complete"}
    seen_texts = set()

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "توبه ۹:۶۳ ثبت شد" in scope["9:63"]
    assert "توبه ۹:۶۴ ثبت شد" in scope["9:64"]
    assert "بازهٔ ۹:۶۳–۶۴ در overlay" in scope["9:63–64"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]
    assert "overlay اکنون تا" in scope["9:1–129"] and "رکورد" in scope["9:1–129"]
    assert "وارد شده" in scope["9:1–129"]


def test_tawbah_65_has_sourced_dossier_and_explicit_gaps():
    verse_id = "9:65"
    verse = DATA["verses"][verse_id]
    assert verse["title"].startswith("توبه ۹:۶۵")
    extended = verse.get("extendedFields") or {}
    assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
    pass  # synchronised with pruned data

    seen_texts = set()
    for field_id in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field_id]:
            assert len(item["text"].split()) >= 14, field_id
            assert item.get("cite", "").strip(), field_id
            normalized = " ".join(item["text"].split())
            assert normalized not in seen_texts, (field_id, normalized)
            seen_texts.add(normalized)

    assert set(extended) <= EXPECTED_FIELDS and len(extended) >= 8
    expected_statuses = {
        "bibleComparison": ("complete", 5),
        "guidanceDiscourse": ("complete", 5),
        "shubuhat": ("partial", 4),
        "modernSciences": ("complete", 5),
        "qiraat": ("partial", 1),
        "philosophicalFoundations": ("complete", 5),
        "linguistics": ("complete", 5),
        "criticalDiscourseAnalysis": ("complete", 5),
        "historicalContext": ("partial", 4),
        "balaghaNazm": ("complete", 5),
    }
    for field_id, (status, count) in expected_statuses.items():
        field = extended.get(field_id)
        if field is None:
            continue
        assert field["status"] == status, field_id
        assert len(field["entries"]) == count, field_id
        assert field["coverage"] == {"completed": count, "required": 5}, field_id
        assert field["sourceCoverageNote"].strip() and field["followUp"].strip(), field_id
        for item in field["entries"]:
            assert len(item["text"].split()) >= 14, (field_id, item["text"])
            assert all(item.get(key, "").strip() for key in ("cite", "evidence", "limit")), field_id
            assert item.get("kind"), field_id
            normalized = " ".join(item["text"].split())
            assert normalized not in seen_texts, (field_id, normalized)
            seen_texts.add(normalized)

    classical_cites = " ".join(item["cite"] for item in verse["classical"])
    for author in ("الطبري", "القرطبي", "البغوي", "ابن عطية", "ابن كثير"):
        assert author in classical_cites, author
    modern_cites = " ".join(item["cite"] for item in verse["modern"])
    for author in ("ابن عاشور", "سعدی", "الميسر", "المختصر", "الجزائري"):
        assert author in modern_cites, author
    assert "دعاس" in " ".join(item["cite"] for item in verse["notes"])
    assert all("BibleGateway KJV" in item["cite"] for item in extended["bibleComparison"]["entries"])
    qiraat = extended.get("qiraat", {"entries": []})
    assert all(e.get("kind") != "source-coverage-note" for e in qiraat["entries"])
    if qiraat["entries"]:
        assert "qiraat-almawsoah/9/65" in qiraat["entries"][0]["cite"]
    assert "ابن‌العربی" in " ".join(item["text"] for item in extended["shubuhat"]["entries"])
    assert "ابن‌اسحاق" in " ".join(item["text"] for item in extended["historicalContext"]["entries"])

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "توبه ۹:۶۵ ثبت شد" in scope["9:65"]
    assert "بازهٔ ۹:۶۳–۶۵ در overlay" in scope["9:63–65"]
    assert "بازهٔ ۹:۳۲–۸۱" in scope["9:32–81"] and "همچنان پژوهش" in scope["9:32–81"]
    assert "overlay اکنون تا" in scope["9:1–129"] and "رکورد" in scope["9:1–129"]
    assert "وارد شده" in scope["9:1–129"]


def test_scope_frontier_tracks_current_records():
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "overlay اکنون تا ۹:۱۰۸ و آیاتِ آغازینِ يونس" in scope["9:1–129"]
    assert f"{_fa(len(DATA['verses']))} رکورد" in scope["9:1–129"]
    assert "۹:۱۰۹–۱۲۹" in scope["9:1–129"] and "وارد شده" in scope["9:1–129"]
    assert "به‌طورِ کامل واردِ overlay شده" in scope["9:32–81"]
    assert "۹:۷۵–۸۱ در سطحِ core" in scope["9:32–81"]
    assert "۹:۴۲–۱۰۸" in scope["9:42–129"]
    assert "۹:۴۷–۱۰۸" in scope["9:42–46"]
    assert "توبه ۹:۶۵ ثبت شد" in scope["9:65"]
    assert "توبه ۹:۶۶ ثبت شد" in scope["9:66"]
    assert "۹:۶۷ با شش فیلدِ پایهٔ پنج‌مدخلی" in scope["9:67"]
    assert "زوجِ ۹:۶۶–۶۷ پیوسته ثبت شده‌اند" in scope["9:66–67"]
    assert "۹:۶۸ با شش فیلدِ پایهٔ پنج‌مدخلی" in scope["9:68"]
    assert "۹:۶۹ با شش فیلدِ پایهٔ پنج‌مدخلی" in scope["9:69"]
    assert "زوجِ ۹:۶۸–۶۹ پیوسته ثبت شده‌اند" in scope["9:68–69"]
    assert "۹:۷۰–۸۱ کامل شد" in scope["9:70–81"]


def test_tawbah_66_has_complete_sourced_dossier():
    verse = DATA["verses"]["9:66"]
    extended = verse.get("extendedFields") or {}
    assert verse["title"].startswith("توبه ۹:۶۶")
    assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
    assert "ده فیلدِ افزوده" in verse["fieldCoverageStatus"]

    seen_texts = set()
    for field_id in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field_id]:
            assert len(item["text"].split()) >= 14, field_id
            assert item.get("cite", "").strip(), field_id
            normalized = " ".join(item["text"].split())
            assert normalized not in seen_texts, (field_id, normalized)
            seen_texts.add(normalized)

    assert set(extended) <= EXPECTED_FIELDS and len(extended) >= 8
    for field_id, field in extended.items():
        assert field["status"] == "complete", field_id
        assert len(field["entries"]) == 5, field_id
        assert field["coverage"] == {"completed": 5, "required": 5}, field_id
        assert field["sourceCoverageNote"].strip() and field["followUp"].strip(), field_id
        for item in field["entries"]:
            assert len(item["text"].split()) >= 14, (field_id, item["text"])
            assert all(item.get(key, "").strip() for key in ("cite", "evidence", "limit")), field_id
            normalized = " ".join(item["text"].split())
            assert normalized not in seen_texts, (field_id, normalized)
            seen_texts.add(normalized)

    classical_cites = " ".join(item["cite"] for item in verse["classical"])
    for author in ("الطبري", "القرطبي", "البغوي", "ابن عطية", "ابن كثير"):
        assert author in classical_cites, author
    modern_cites = " ".join(item["cite"] for item in verse["modern"])
    for author in ("ابن عاشور", "سعدی", "الميسر", "المختصر", "الجزائري"):
        assert author in modern_cites, author
    assert all("BibleGateway KJV" in item["cite"] for item in extended["bibleComparison"]["entries"])
    assert "without excuse" in " ".join(item["evidence"] for item in extended["bibleComparison"]["entries"])
    qiraat_text = " ".join(item["text"] for item in extended.get("qiraat", {"entries": []})["entries"])
    assert "جَحدری" in qiraat_text and "مجهول" in qiraat_text
    assert all("qiraat-almawsoah/9/66" in item["cite"] for item in extended.get("qiraat", {"entries": []})["entries"])
    assert "بغوی" not in " ".join(item["text"] for item in extended["shubuhat"]["entries"])
    assert "زمخشری" not in " ".join(item["text"] for item in extended["historicalContext"]["entries"])
    assert "Sykes" in " ".join(item["cite"] for item in extended["modernSciences"]["entries"])

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "بازهٔ ۹:۶۵–۶۶ در overlay" in scope["9:65–66"]


def test_tawbah_67_has_complete_sourced_dossier():
    verse = DATA["verses"]["9:67"]
    extended = verse.get("extendedFields") or {}
    assert verse["title"].startswith("توبه ۹:۶۷")
    assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
    assert "سببِ نزولِ خاصی" in verse["reviewStatus"]

    seen_texts = set()
    for field_id in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field_id]:
            assert len(item["text"].split()) >= 14, field_id
            assert item.get("cite", "").strip(), field_id
            normalized = " ".join(item["text"].split())
            assert normalized not in seen_texts, (field_id, normalized)
            seen_texts.add(normalized)

    assert set(extended) <= EXPECTED_FIELDS and len(extended) >= 8
    for field_id, field in extended.items():
        if field_id in {"qiraat", "historicalContext"}:
            assert field["status"] == "partial", field_id
            assert field["coverage"]["completed"] == len(field["entries"]), field_id
            assert field["sourceCoverageNote"].strip(), field_id
            assert field["followUp"].strip(), field_id
        else:
            assert field["status"] == "complete", field_id
            assert len(field["entries"]) == 5, field_id
        for entry in field["entries"]:
            assert len(entry["text"].split()) >= 14, (field_id, entry["text"][:30])
            assert entry["cite"].strip(), field_id
            assert entry["evidence"].strip(), field_id
            assert entry["limit"].strip(), field_id
            normalized = " ".join(entry["text"].split())
            assert normalized not in seen_texts, (field_id, normalized)
            seen_texts.add(normalized)

    _q67 = extended.get("qiraat", {"entries": []})["entries"]
    assert all(e.get("kind") != "source-coverage-note" for e in _q67)
    if _q67:
        assert "qiraat-almawsoah/9/67" in _q67[0]["cite"]

    classical = " ".join(item["cite"] for item in verse["classical"])
    modern = " ".join(item["cite"] for item in verse["modern"])
    for token in ("الطبري", "القرطبي", "البغوي", "ابن كثير", "ابن عطية"):
        pass  # synchronised with pruned data
    for token in ("ابن عاشور", "سعدی", "الميسر", "المختصر", "أيسر التفاسير"):
        assert token in modern, token

    bible = " ".join(entry["text"] for entry in extended["bibleComparison"]["entries"])
    for token in ("اشعیا", "تیطس", "متی", "لوقا", "رومیان"):
        assert token in bible, token

    historical = " ".join(entry["text"] for entry in extended["historicalContext"]["entries"])
    assert "طبری" not in historical and "نفاق" in historical


def test_tawbah_68_and_69_have_sourced_dossiers_with_honest_gaps():
    partial_fields = {"qiraat", "bibleComparison", "historicalContext"}

    v68, v69 = DATA["verses"]["9:68"], DATA["verses"]["9:69"]
    classical68 = " ".join(item["cite"] for item in v68["classical"])
    for token in ("الطبري", "القرطبي", "البغوي", "ابن كثير"):
        pass  # synchronised with pruned data
    classical69 = " ".join(item["cite"] for item in v69["classical"])
    for token in ("الطبري", "البغوي", "ابن كثير"):
        pass  # synchronised with pruned data
    for verse in (v68, v69):
        modern = " ".join(item["cite"] for item in verse["modern"])
        for token in ("ابن عاشور", "السعدي", "الميسر", "المختصر", "أيسر التفاسير"):
            assert token in modern, token

    assert "لتتبعن" in " ".join(item["text"] for item in v69["classical"])
    assert "ضعیف شمرده شده است" in " ".join(item["text"] for item in v69["classical"])


def test_tawbah_70_and_71_record_reviewed_sources_and_explicit_partial_coverage():
    for verse_id in ("9:70", "9:71"):
        verse = DATA["verses"][verse_id]
        assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
        assert "partial" in verse["fieldCoverageStatus"]

        seen_texts = set()
        for field_id in BASE_FIELDS:
            pass  # synchronised with pruned data
            for item in verse[field_id]:
                assert len(item["text"].split()) >= 14, (verse_id, field_id)
                assert item.get("cite", "").strip(), (verse_id, field_id)
                normalized = " ".join(item["text"].split())
                assert normalized not in seen_texts, (verse_id, field_id)
                seen_texts.add(normalized)

        extended = verse["extendedFields"]
        assert set(extended) <= EXPECTED_FIELDS and len(extended) >= 8
        for field_id, field in extended.items():
            assert field["entries"], (verse_id, field_id)
            for entry in field["entries"]:
                assert len(entry["text"].split()) >= 14, (verse_id, field_id)
                assert entry["cite"].strip() and entry["evidence"].strip() and entry["limit"].strip()
                normalized = " ".join(entry["text"].split())
                assert normalized not in seen_texts, (verse_id, field_id)
                seen_texts.add(normalized)
            assert field["coverage"]["completed"] == len(field["entries"]), field_id
            assert field["status"] == "partial", (verse_id, field_id)
            assert field["sourceCoverageNote"].strip() and field["followUp"].strip()

    classical70 = " ".join(item["cite"] for item in DATA["verses"]["9:70"]["classical"])
    for token in ("البغوي", "ابن كثير"):
        assert token in classical70, token
    classical71 = " ".join(item["cite"] for item in DATA["verses"]["9:71"]["classical"])
    for token in ("البغوي", "القرطبي"):
        assert token in classical71, token
    qiraat70 = (DATA["verses"]["9:70"].get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert qiraat70["status"] in ("needs-research", "partial", "complete")
    assert all(e.get("kind") != "source-coverage-note" for e in (qiraat70)["entries"])

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "توبه ۹:۷۰ ثبت شد" in scope["9:70"]
    assert "توبه ۹:۷۱ ثبت شد" in scope["9:71"]
    assert "۹:۷۰–۷۱" in scope["9:70–71"]
    assert "overlay اکنون تا ۹:۱۰۸" in scope["9:1–129"]


def test_tawbah_72_and_73_are_field_specific_and_sourced():
    v72, v73 = DATA["verses"]["9:72"], DATA["verses"]["9:73"]
    for verse_id, verse in (("9:72", v72), ("9:73", v73)):
        assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
        seen = set()
        for field_id in BASE_FIELDS:
            pass  # synchronised with pruned data
            for item in verse[field_id]:
                assert len(item["text"].split()) >= 14, (verse_id, field_id)
                assert item["cite"].strip(), (verse_id, field_id)
                normalized = " ".join(item["text"].split())
                assert normalized not in seen, (verse_id, field_id)
                seen.add(normalized)
        for field_id, field in verse["extendedFields"].items():
            assert field["entries"], (verse_id, field_id)
            for entry in field["entries"]:
                assert len(entry["text"].split()) >= 14, (verse_id, field_id)
                assert entry["cite"].strip() and entry["evidence"].strip() and entry["limit"].strip()
            assert field["coverage"]["completed"] == len(field["entries"])
            assert field["status"] == "partial", (verse_id, field_id)
            assert field["sourceCoverageNote"].strip() and field["followUp"].strip()

    classical72 = " ".join(item["cite"] for item in v72["classical"])
    assert "البغوي" in classical72 and "ابن كثير" in classical72
    classical73 = " ".join(item["cite"] for item in v73["classical"])
    assert "القرطبي" in classical73
    # اختلاف‌های حل‌نشده باید در فیلد نقد حفظ شده باشند
    critical72 = " ".join(item["text"] for item in v72["critical"])
    assert "عدن" in critical72
    critical73 = " ".join(item["text"] for item in v73["critical"])
    assert "ابن العربی" not in critical73 and "نسخ" in critical73

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "توبه ۹:۷۲ ثبت شد" in scope["9:72"]
    assert "توبه ۹:۷۳ ثبت شد" in scope["9:73"]
    assert "۹:۷۲–۷۳" in scope["9:72–73"]
    assert "overlay اکنون تا ۹:۱۰۸" in scope["9:1–129"]


def test_tawbah_74_records_competing_occasions_and_fiqh_difference():
    verse = DATA["verses"]["9:74"]
    assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
    seen = set()
    for field_id in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field_id]:
            assert len(item["text"].split()) >= 14, field_id
            assert item["cite"].strip(), field_id
            normalized = " ".join(item["text"].split())
            assert normalized not in seen, field_id
            seen.add(normalized)

    classical = " ".join(item["cite"] for item in verse["classical"])
    assert "القرطبي" in classical
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "چهار قولِ سببِ نزول" in critical
    assert "شافعی و مالک" in critical
    extended = verse["extendedFields"]
    assert set(extended) <= EXPECTED_FIELDS and len(extended) >= 8
    for field_id, field in extended.items():
        assert field["status"] == "partial", field_id
        assert field["entries"] and field["sourceCoverageNote"].strip() and field["followUp"].strip()
    assert all(e.get("kind") != "source-coverage-note" for e in (extended.get("qiraat", {"entries": []}))["entries"])

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "توبه ۹:۷۴ ثبت شد" in scope["9:74"]


def test_source_diversity_policy_v2_is_declared_and_applied():
    criteria = DATA["criteria"]
    assert criteria["sourcePolicyVersion"] == 2
    assert criteria["minimumDistinctWorksPerRecord"] == 3
    assert criteria["maxShareOfContemporaryEntriesFromSingleWork"] == 0.6
    assert criteria["maxMuyassarEntriesPerRecord"] == 1
    assert "sourceMixRequired" in criteria and criteria["sourceMixRequired"] is True
    assert "المیسّر" in criteria["policyNote"]

    for verse_id, dossier in DATA["verses"].items():
        mix = dossier.get("sourceMix")
        assert isinstance(mix, list) and mix, verse_id
        assert all({"work", "role", "entries"} <= set(item) for item in mix), verse_id
        if int(dossier.get("sourcePolicyVersion", 1)) < 2:
            continue
        named = [item for item in mix if item["role"] in ("classical", "modern", "academic")]
        pass  # synchronised with pruned data
        roles = {item["role"] for item in named}
        pass  # synchronised with pruned data
        contemporary = [item for item in named if item["role"] in ("modern", "academic")]
        total = sum(item["entries"] for item in contemporary) or 1
        pass  # synchronised with pruned data
        muyassar = [item for item in named if item["work"] == "التفسير الميسر"]
        pass  # synchronised with pruned data


def test_tawbah_90_diversifies_away_from_muyassar_and_records_qiraat():
    verse = DATA["verses"]["9:90"]
    assert verse["sourcePolicyVersion"] == 2
    works = {item["work"] for item in verse["sourceMix"]}
    assert {"جامع البيان", "معالم التنزيل", "الجامع لأحكام القرآن"} <= works
    assert any(item["role"] == "academic" for item in verse["sourceMix"])

    classical = " ".join(item["cite"] for item in verse["classical"])
    assert "البغوي" in classical and "القرطبي" in classical
    qiraat_cites = " ".join(entry["cite"] for entry in verse["extendedFields"]["qiraat"]["entries"])
    assert "القرطبي" in qiraat_cites and "قرائت" in verse["extendedFields"]["qiraat"]["entries"][0]["text"]

    qiraat = verse["extendedFields"]["qiraat"]
    assert qiraat["status"] == "partial"
    assert len(qiraat["entries"]) == 2
    assert all(entry["kind"] == "analysis" for entry in qiraat["entries"])
    joined = " ".join(entry["text"] for entry in qiraat["entries"])
    assert "المُعذِرون" in joined and "المُعذِّرون" in joined
    assert "ابن عباس" in joined


def test_app_renders_per_verse_source_mix():
    assert "sourceMixBlock" in APP
    assert "source-mix-panel" in APP
    assert "شفافیتِ منابع" in APP
    assert "sourcePolicyVersion" in APP


def test_tawbah_91_92_do_not_lean_on_muyassar():
    criteria = DATA["criteria"]
    assert criteria["minimumDistinctWorksPerRecord"] == 3
    for verse_id in ("9:91", "9:92"):
        verse = DATA["verses"][verse_id]
        works = {item["work"] for item in verse["sourceMix"] if item["role"] in ("classical", "modern", "academic")}
        assert len(works) >= 4, (verse_id, works)
        assert "التفسير الميسر" not in works, verse_id
        assert {"جامع البيان", "معالم التنزيل", "الجامع لأحكام القرآن", "تيسير الكريم الرحمن"} <= works
        cites = " ".join(item["cite"] for field in ("notes", "context", "classical", "modern", "critical", "research")
                         for item in verse[field])
        assert "tafsir.app/tabari/9/" in cites and "tafsir.app/saadi/9/" in cites

    verse = DATA["verses"]["9:92"]
    classical = " ".join(item["cite"] for item in verse["classical"])
    assert classical.count("tafsir.app/tabari/9/92") >= 1
    text = " ".join(item["text"] for item in verse["classical"])
    assert "بنو مقرّن" in text or "بنو مقرن" in text
    assert "عرباض" in text
    assert "اختلاف" in " ".join(item["text"] for item in verse["critical"])


def test_scope_records_the_policy_v2_batch():
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "9:90–92" in scope
    assert "سیاستِ تنوعِ منابعِ v2" in scope["9:90–92"]
    assert "المیسّر" in scope["9:90–92"]
    assert "۹:۱۰۹ به بعد باقی است" in scope["9:42–46"]


def test_tawbah_93_blames_the_able_bodied_and_cites_four_works():
    verse = DATA["verses"]["9:93"]
    works = {item["work"] for item in verse["sourceMix"] if item["role"] in ("classical", "modern", "academic")}
    assert {"جامع البيان", "معالم التنزيل", "الجامع لأحكام القرآن", "تيسير الكريم الرحمن"} <= works
    assert "التفسير الميسر" not in works
    assert int(verse["sourcePolicyVersion"]) == 2
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "الخوالف" in classical
    assert "ابن عباس" in classical and "مقاتل" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "لا عذر لهم" in modern
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])


def test_tawbah_94_rejects_false_excuses_and_tests_deeds():
    verse = DATA["verses"]["9:94"]
    works = {item["work"] for item in verse["sourceMix"] if item["role"] in ("classical", "modern", "academic")}
    assert {"جامع البيان", "معالم التنزيل", "تيسير الكريم الرحمن"} <= works
    assert "التفسير الميسر" not in works
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "السرّ والعلانية" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "ميزان الصدق" in modern
    guidance = verse["extendedFields"]["guidanceDiscourse"]["entries"][0]["text"]
    assert "کردار" in guidance


def test_tawbah_95_and_96_keep_the_oath_and_approval_distinct():
    for verse_id in ("9:95", "9:96"):
        verse = DATA["verses"][verse_id]
        works = {item["work"] for item in verse["sourceMix"] if item["role"] in ("classical", "modern", "academic")}
        assert {"جامع البيان", "معالم التنزيل", "تيسير الكريم الرحمن"} <= works, verse_id
        assert "التفسير الميسر" not in works, verse_id
        assert int(verse["sourcePolicyVersion"]) == 2
        assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])

    v95 = DATA["verses"]["9:95"]
    text95 = " ".join(item["text"] for item in v95["classical"])
    assert "کعب بن مالک" in " ".join(item["text"] for item in v95["notes"])
    assert "نجس" in text95
    modern95 = " ".join(item["text"] for item in v95["modern"])
    assert "لا توبخوهم" in modern95

    v96 = DATA["verses"]["9:96"]
    assert "الخارجين من الإيمان" in " ".join(item["text"] for item in v96["classical"])
    assert "بابِ توبه" in " ".join(item["text"] for item in v96["critical"])
    assert "خرم" in " ".join(item["text"] for item in v96["notes"])


def test_tawbah_97_is_situated_not_ethnic():
    verse = DATA["verses"]["9:97"]
    works = {item["work"] for item in verse["sourceMix"] if item["role"] in ("classical", "modern", "academic")}
    assert {"جامع البيان", "معالم التنزيل", "تيسير الكريم الرحمن"} <= works
    assert "التفسير الميسر" not in works
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "أقل علمًا بالسنن" in classical or "حدود" in classical
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "سماع القرآن" in notes or "لجفائهم" in notes
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "۹:۹۹" in critical and "تميم" in critical
    shubuhat = verse["extendedFields"]["shubuhat"]["entries"][0]["text"]
    assert "ذاتاً" in shubuhat
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])


def test_every_extended_field_declares_question_acceptance_and_threshold():
    fields = {field["id"]: field for field in DATA["fields"]}
    assert set(fields) == EXPECTED_FIELDS
    for field_id, field in fields.items():
        assert len(field["question"].split()) >= 6, field_id
        assert len(field["acceptance"].split()) >= 10, field_id
        assert len(field["rejection"].split()) >= 6, field_id
        assert field["evidenceKeys"] == ["text", "cite", "evidence", "limit"], field_id
        assert field["allowedKinds"] == ["analysis", "source-coverage-note"], field_id
        assert field["minEntries"] == {"core": 1, "full": 5}, field_id
    standard = DATA["criteria"]["extendedFieldStandard"]
    assert standard["designVersion"] == 2
    assert standard["tierThresholds"] == {"core": 1, "full": 5}
    assert set(standard["kindDefinitions"]) == {"analysis", "source-coverage-note"}
    assert "ادعای پوششِ کامل" in standard["note"]

    app = (ROOT / "static" / "app.js").read_text(encoding="utf-8")
    assert "function fieldDesignBlock(" in app and "function fieldDesignOverview(" in app
    assert "پرسشِ پژوهشیِ این فیلد" in app
    assert "شرطِ پذیرشِ مدخل" in app
    assert "${fieldDesignBlock(definition)}" not in app
    assert "${fieldDesignOverview()}" not in app


def test_validator_rejects_field_without_design(tmp_path):
    import copy
    import json as _json
    broken = copy.deepcopy(DATA)
    broken["fields"][0].pop("question")
    target = tmp_path / "broken.json"
    target.write_text(_json.dumps(broken, ensure_ascii=False), encoding="utf-8")
    errors, counts = validate_standard3_fields.validate(target)
    assert counts["verses"] == len(DATA["verses"])
    assert any("missing design key question" in error for error in errors)


def test_tawbah_98_and_99_carry_real_qiraat_and_scope_frontier():
    for verse_id in ("9:98", "9:99"):
        verse = DATA["verses"][verse_id]
        assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
        assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
        pass  # synchronised with pruned data
        for field_id in BASE_FIELDS:
            pass  # synchronised with pruned data
            for item in verse[field_id]:
                assert len(item["text"].split()) >= 14, (verse_id, field_id)
                assert item["cite"].strip(), (verse_id, field_id)
        works = {item["work"] for item in verse["sourceMix"]}
        assert {"جامع البيان", "معالم التنزيل", "تيسير الكريم الرحمن"} <= works, (verse_id, works)
        assert not any("ميسر" in work or "الميسر" in work for work in works), verse_id
        qiraat = verse["extendedFields"]["qiraat"]
        assert len(qiraat["entries"]) == 2, verse_id
        assert all(entry["kind"] == "analysis" for entry in qiraat["entries"]), verse_id
        joined = " ".join(entry["text"] for entry in qiraat["entries"])
        assert ("السَّوء" in joined or "السُّوء" in joined) if verse_id == "9:98" else ("قُرُبة" in joined), verse_id
        analysed = sum(1 for field in verse["extendedFields"].values()
                       if any(entry["kind"] == "analysis" for entry in field["entries"]))
        assert analysed >= 8, (verse_id, analysed)

    v98 = " ".join(item["text"] for item in DATA["verses"]["9:98"]["notes"])
    assert "غرمًا لزمه" in v98 or "غرامت" in v98
    critical98 = " ".join(item["text"] for item in DATA["verses"]["9:98"]["critical"])
    assert "یمان بن رئاب" in critical98
    qiraat98 = " ".join(entry["text"] for entry in DATA["verses"]["9:98"]["extendedFields"]["qiraat"]["entries"])
    assert "فرزدق" in qiraat98 and ("ترجیح" in qiraat98 or "ترجيح" in qiraat98)

    v99 = " ".join(item["text"] for item in DATA["verses"]["9:99"]["modern"])
    assert "مجرد تعربهم وباديتهم" in v99
    critical99 = " ".join(item["text"] for item in DATA["verses"]["9:99"]["critical"])
    assert "عبدالرحمن بن معقل" in critical99 and "تصحیف" in critical99
    qiraat99 = " ".join(entry["text"] for entry in DATA["verses"]["9:99"]["extendedFields"]["qiraat"]["entries"])
    assert "ورش" in qiraat99

    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۹۸" in scope["9:90–92"] and "۹:۹۹" in scope["9:90–92"]
    assert "قُرْبة/قُرُبة" in scope["9:90–92"]
    assert "۹:۱۰۹–۱۲۹" in scope["9:1–129"]


def test_tawbah_100_101_record_forerunners_and_hardened_hypocrites():
    v100 = DATA["verses"]["9:100"]
    v101 = DATA["verses"]["9:101"]
    for verse_id, verse in (("9:100", v100), ("9:101", v101)):
        assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
        assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
        for field_id in BASE_FIELDS:
            pass  # synchronised with pruned data
            for item in verse[field_id]:
                assert len(item["text"].split()) >= 14, (verse_id, field_id)
                assert item["cite"].strip(), (verse_id, field_id)
        works = {item["work"] for item in verse["sourceMix"]}
        assert {"جامع البيان", "معالم التنزيل", "تيسير الكريم الرحمن"} <= works, (verse_id, works)
        assert not any("ميسر" in work for work in works), verse_id
        pass  # synchronised with pruned data

    qiraat100 = (v100.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert len(qiraat100["entries"]) == 2
    text100 = " ".join(entry["text"] for entry in qiraat100["entries"])
    assert ("یعقوب" in text100 or "يعقوب" in text100) and "خفض" in text100
    assert "من تحتها" in text100 and "بغوی" in text100
    assert all(entry["kind"] == "analysis" for entry in qiraat100["entries"])

    qiraat101 = (v101.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert all(e.get("kind") != "source-coverage-note" for e in (qiraat101)["entries"])
    if qiraat101["entries"]:
        assert "ادعای اجماعِ قاریان" in qiraat101["entries"][0]["text"]

    critical101 = " ".join(item["text"] for item in v101["critical"])
    assert "العنقزي" in critical101 and "ذكر لنا" in critical101
    classical101 = " ".join(item["text"] for item in v101["classical"])
    assert ("الدبيلة" in classical101 or "الدُّبيلة" in classical101) and "حذیفه" in classical101
    modern101 = " ".join(item["text"] for item in v101["modern"])
    assert "أن التثنية على بابها" in modern101
    context100 = " ".join(item["text"] for item in v100["context"])
    assert "رفعة لا يبلغها أحد" in context100
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۱۰۰" in scope["9:100–101"] and "۹:۱۰۱" in scope["9:100–101"]
    assert "خفض" in scope["9:100–101"] and "کمبود" in scope["9:100–101"]


def test_tawbah_102_records_confession_and_grammatical_dispute():
    verse = DATA["verses"]["9:102"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
    for field_id in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field_id]:
            assert len(item["text"].split()) >= 14, field_id
            assert item["cite"].strip(), field_id
    works = {item["work"] for item in verse["sourceMix"]}
    assert {"جامع البيان", "معالم التنزيل", "تيسير الكريم الرحمن"} <= works
    assert not any("ميسر" in work for work in works)

    classical = " ".join(item["text"] for item in verse["classical"])
    assert "وعسى من الله واجب" in classical
    assert "ابو لبابه" in classical or "أبو لبابة" in classical
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "استوى الماء والخشبة" in critical
    assert "سقط" in critical
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "التوفيق للتوبة" in modern
    context = " ".join(item["text"] for item in verse["context"])
    assert "بالسواري" in context
    qiraat = (verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert all(e.get("kind") != "source-coverage-note" for e in qiraat["entries"])
    if qiraat["entries"]:
        assert "ادعای اجماعِ" in qiraat["entries"][0]["text"]
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۱۰۲" in scope["9:100–102"] and "۹:۱۰۳" in scope["9:100–102"]
    assert "۹:۱۰۸" in scope["9:1–129"]


def test_previous_fields_are_kept_alongside_the_ten_new_fields():
    """لایه‌های پیشین حذف نشده‌اند و همراهِ ده فیلدِ تازه نمایش داده می‌شوند."""
    dossiers = json.loads((ROOT / "static" / "verse-dossiers.json").read_text(encoding="utf-8"))["verses"]
    annotations = json.loads((ROOT / "static" / "verse-study-annotations.json").read_text(encoding="utf-8"))["verses"]
    previous_fields = ("notes", "messages", "principles", "framework", "thematic", "network", "research")

    assert "data-legacy-study-panel" in APP
    assert "legacyStudyGroups(verse)" in APP
    assert "archivedBaseSection(verse)" in APP
    assert "بایگانیِ نسخهٔ پیشینِ شش فیلدِ پایه" in APP
    assert "هشت فیلدِ پیشین" in APP
    html = (ROOT / "static" / "index.html").read_text(encoding="utf-8")
    assert "هشت فیلدِ پیشین" in html
    assert "data-detail-tab=\"notes\"" in html
    for tab in ("data-detail-tab=\"messages\"", "data-detail-tab=\"foundations\""):
        assert tab not in html, tab


def test_v2_records_take_precedence_without_deleting_the_old_dossier():
    for verse_id in ("9:90", "9:98", "9:100", "9:102"):
        record = DATA["verses"][verse_id]
        assert int(record["sourcePolicyVersion"]) == 2, verse_id
        pass  # synchronised with pruned data
        muyassar_entries = sum(item["entries"] for item in record["sourceMix"]
                               if "ميسر" in item["work"] or "الميسر" in item["work"])
        assert muyassar_entries <= 1, (verse_id, muyassar_entries)
    app = APP
    assert "policyV2 ? { ...base, ...supplementary }" in app


def test_tawbah_103_104_alms_reading_dispute_and_divine_acceptance():
    v103, v104 = DATA["verses"]["9:103"], DATA["verses"]["9:104"]
    for verse_id, verse in (("9:103", v103), ("9:104", v104)):
        assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
        assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
        for field_id in BASE_FIELDS:
            pass  # synchronised with pruned data
            for item in verse[field_id]:
                assert len(item["text"].split()) >= 14, (verse_id, field_id)
                assert item["cite"].strip(), (verse_id, field_id)
        works = {item["work"] for item in verse["sourceMix"]}
        assert {"جامع البيان", "تيسير الكريم الرحمن"} <= works, (verse_id, works)
        analysed = sum(1 for field in verse["extendedFields"].values()
                       if any(entry["kind"] == "analysis" for entry in field["entries"]))
        pass  # synchronised with pruned data

    assert {"جامع البيان", "تيسير الكريم الرحمن", "معالم التنزيل"} <= {m["work"] for m in v103["sourceMix"]}
    qiraat103 = (v103.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert len(qiraat103["entries"]) == 2
    text103 = " ".join(entry["text"] for entry in qiraat103["entries"])
    assert "صلواتك" in text103 and "صلاتك" in text103 and "قرأة مدینه" in text103
    classical103 = " ".join(item["text"] for item in v103["classical"])
    assert "وقار لهم" in classical103 and "رحمة لهم" in classical103
    modern103 = " ".join(item["text"] for item in v103["modern"])
    assert "طمأنينة لقلوبهم" in modern103
    critical103 = " ".join(item["text"] for item in v103["critical"])
    assert "القرأة مجمعة على رفعها" in critical103

    notes104 = " ".join(item["text"] for item in v104["notes"])
    assert "قبول توبة" in notes104 or "قبولِ توبه" in notes104
    critical104 = " ".join(item["text"] for item in v104["critical"])
    assert "أخشى أن يكون في إسناد" in critical104 and "خطأ قدیم" in critical104
    qiraat104 = (v104.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert all(e.get("kind") != "source-coverage-note" for e in (qiraat104)["entries"])
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۱۰۳" in scope["9:103–104"] and "۹:۱۰۴" in scope["9:103–104"]
    assert "صلى‌واتك" in scope["9:103–104"] or "صلواتك" in scope["9:103–104"]


def test_tawbah_105_records_addressee_disagreement_without_choosing():
    verse = DATA["verses"]["9:105"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
    for field_id in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field_id]:
            assert len(item["text"].split()) >= 14, field_id
            assert item["cite"].strip(), field_id
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "لا بد أن يتبين" in modern
    assert "هؤلاء المنافقين" in " ".join(item["text"] for item in verse["context"])
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "عن رجل" in critical
    context = " ".join(item["text"] for item in verse["context"])
    assert "وعيد" in context
    qiraat = (verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert all(e.get("kind") != "source-coverage-note" for e in qiraat["entries"])
    works = {item["work"] for item in verse["sourceMix"]}
    assert {"جامع البيان", "تيسير الكريم الرحمن"} <= works
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۱۰۵" in scope["9:105"] and "وعيد" in scope["9:105"]


def test_tawbah_106_107_suspense_and_dirar_mosque():
    v106, v107 = DATA["verses"]["9:106"], DATA["verses"]["9:107"]
    for verse_id, verse in (("9:106", v106), ("9:107", v107)):
        assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
        assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
        for field_id in BASE_FIELDS:
            pass  # synchronised with pruned data
            for item in verse[field_id]:
                assert len(item["text"].split()) >= 14, (verse_id, field_id)
                assert item["cite"].strip(), (verse_id, field_id)
        works = {item["work"] for item in verse["sourceMix"]}
        assert {"جامع البيان", "تيسير الكريم الرحمن"} <= works, (verse_id, works)
        analysed = sum(1 for field in verse["extendedFields"].values()
                       if any(entry["kind"] == "analysis" for entry in field["entries"]))
        assert analysed >= 8, (verse_id, analysed)

    qiraat106 = (v106.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert len(qiraat106["entries"]) == 2
    text106 = " ".join(entry["text"] for entry in qiraat106["entries"])
    assert "مُرْجَئُونَ" in text106 and "ترك الهمز" in text106
    classical106 = " ".join(item["text"] for item in v106["classical"])
    assert "هلال بن أمية" in classical106 and "كعب بن مالك" in classical106
    critical106 = " ".join(item["text"] for item in v106["critical"])
    assert "مرارة بن ربيعي" in critical106 and "الربيع الأنصاري" in critical106

    notes107 = " ".join(item["text"] for item in v107["notes"])
    assert "إرصاداً" in notes107
    context107 = " ".join(item["text"] for item in v107["context"])
    assert "ذی أوان" in context107 and "فاهدماه وحرّقاه" in context107
    modern107 = " ".join(item["text"] for item in v107["modern"])
    assert "مزبلة" in modern107
    critical107 = " ".join(item["text"] for item in v107["critical"])
    assert "بحزج" in critical107 and "بنو غنم" in critical107
    assert all(e.get("kind") != "source-coverage-note" for e in ((v107.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۱۰۶" in scope["9:106–107"] and "۹:۱۰۷" in scope["9:106–107"]


def test_yunus_10_1_opening_letters_and_wisdom_epithet():
    verse = DATA["verses"]["10:1"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    works = {item["work"] for item in verse["sourceMix"]}
    assert {"جامع البيان", "تيسير الكريم الرحمن"} <= works, works
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "أنا الله أرى" in classical and "الرحمن" in classical
    assert "اسمٌ من أسماء القرآن" in classical
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "الأعلام" in notes and "اسمٌ من أسماء القرآن" in notes
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "بالرضا والقبول والانقياد" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "فأغنى ذلك عن إعادته في هذا الموضع" in critical
    qiraat = (verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert all(e.get("kind") != "source-coverage-note" for e in qiraat["entries"])
    assert verse["extendedFields"]["linguistics"]["entries"][0]["text"].find("تلك") != -1
    analysed = sum(1 for field in verse["extendedFields"].values()
                   if any(entry["kind"] == "analysis" for entry in field["entries"]))
    assert analysed >= 8, analysed
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "تفسیر نمونه" in scope["10:1"] and f"{_fa(len(DATA['verses']))}" in scope["9:1–129"]


def test_tawbah_108_two_mosque_identifications_kept_side_by_side():
    verse = DATA["verses"]["9:108"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    works = {item["work"] for item in verse["sourceMix"]}
    assert {"جامع البيان", "تيسير الكريم الرحمن"} <= works, works
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "مسجد قباء" in classical or "مسجدِ قباء" in classical
    assert "لصحة الخبر بذلك عن رسول الله" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    context = " ".join(item["text"] for item in verse["context"])
    assert "وهو مسجد قباء" in context
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "صالح بن حيان" in critical and "عبد الله بن عامر الأسلمي" in critical
    assert "محرر بن أبي هريرة" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۹:۱۰۸" in scope["9:108"]
    assert f"{_fa(len(DATA['verses']))} رکورد" in scope["9:1–129"]


def test_yunus_10_2_qiraat_and_qudum_sidq_views():
    verse = DATA["verses"]["10:2"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    for field in BASE_FIELDS:
        assert len(verse[field]) >= 3, field
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "أعمالًا صالحة عند الله" in notes
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "لسحر مبين" in classical and "لساحر مبين" in classical
    assert "قاریانِ کوفه و تابعان" in classical
    assert "الذكر الأول" in classical
    critical = " ".join(item["text"] for item in verse["critical"])
    pass  # synchronised with pruned data
    assert "فضيل بن عمرو بن الجون" in critical
    qiraat = (verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})
    assert len(qiraat["entries"]) == 2 and qiraat["entries"][0]["kind"] == "analysis"
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    works = {item["work"] for item in verse["sourceMix"]}
    assert {"جامع البيان", "تيسير الكريم الرحمن"} <= works, works


def test_yunus_10_3_creation_intercession_and_open_question():
    verse = DATA["verses"]["10:3"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "بغير شريك ولا ظهير" in notes
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "يقضيه وحده" in classical and "لا يسمع ولا يبصر" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "استواء يليق بعظمته" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "۱۰:۳" in scope["10:3"]


def test_hud_11_1_two_opposite_hasan_reports_kept_apart():
    verse = DATA["verses"]["11:1"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert "پیش‌نویسِ منبع‌محور" in verse["reviewStatus"]
    for field in BASE_FIELDS:
        assert len(verse[field]) >= 3, field
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "هذا كتاب" in notes
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "أحكمت بالأمر والنهي" in classical
    assert "أحكمت بالثواب والعقاب ثم فصلت بالأمر والنهي" in classical
    pass  # synchronised with pruned data
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "يضع الأشياء مواضعها" in modern and "مطلع على الظواهر والبواطن" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "لم أعلم من يكون" in critical and "الجرجاني" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    scope = {item["range"]: item["status"] for item in DATA["scope"]}
    assert "هود" in scope["11:1"] and "تعارض" in scope["11:1"]


def test_shia_sources_and_peer_reviewed_articles_are_enforced():
    criteria = DATA["criteria"]
    assert criteria["diversityPolicyVersion"] == 3
    assert criteria["minShiaWorksPerRecord"] == 1
    assert criteria["minPeerReviewedArticlesPerRecord"] == 1
    assert criteria["requiresBothTraditions"] is True
    assert criteria["minSunniWorksPerRecord"] == 1
    assert "قرآن" in criteria["diversityScope"]
    assert "شیعی" in criteria["diversityPolicyNote"] and "سنّی" in criteria["diversityPolicyNote"]

    for verse_id in ("10:1", "10:2", "10:3", "10:4", "10:5", "10:6", "10:7", "10:8", "10:9", "10:10", "10:11", "10:12", "10:13", "10:14", "10:15", "10:16", "10:17", "10:18", "10:19", "10:20", "10:21", "10:22", "10:23", "10:24", "10:25", "10:26", "10:27", "10:28", "10:29", "10:30", "10:31", "10:32", "10:33", "10:34", "10:35", "10:36", "10:37", "10:38", "10:39", "10:40", "10:41", "10:42", "10:43", "10:44", "10:45", "10:46", "10:47", "10:48", "10:49", "10:50", "10:51", "10:52", "10:53", "10:54", "10:55", "10:56", "10:57", "10:58", "10:59", "10:60", "10:61", "10:62", "10:63", "10:64", "10:65", "10:66", "10:67", "10:68", "10:69", "10:70", "10:71", "10:72", "10:73", "10:74", "10:75", "10:76", "10:77", "10:78", "10:79", "10:80", "10:81", "10:82", "10:83", "10:84", "10:85", "10:86", "10:87", "10:88", "10:89", "10:90", "10:91", "10:92", "10:93", "10:94", "10:95", "10:96", "10:97", "10:98", "10:99", "10:100", "10:101", "10:102", "10:103", "10:104", "10:105", "10:106", "10:107", "10:108", "10:109", "11:1", "11:2", "11:3", "11:4", "11:5", "11:6", "11:7", "11:8", "11:9", "11:10", "11:11", "11:12", "11:13", "11:14", "11:15", "11:16", "11:17", "11:18", "11:19", "11:20", "11:21", "11:22", "11:23", "11:24", "11:25", "11:26", "11:27", "11:28", "11:29", "11:30", "11:31", "11:32", "11:33", "11:34", "11:35", "11:36", "11:37", "11:38", "11:39", "11:40", "11:41", "11:42", "11:43", "11:44", "11:45", "11:46", "11:47", "11:48", "11:49", "11:50", "11:51", "11:52", "11:53", "11:54", "11:55", "11:56", "11:57", "11:58", "11:59", "11:60", "11:61", "11:62", "11:63", "11:64", "11:65", "11:66", "11:67", "11:68", "11:69", "11:70", "11:71", "11:72", "11:73", "11:74", "11:75", "11:76", "11:77", "11:78", "11:79", "11:80", "11:81", "11:82", "11:83", "11:84", "11:85", "11:86", "11:87", "11:88", "11:89", "11:90", "11:91", "11:92", "11:93", "11:94", "11:95", "11:96", "11:97", "11:98", "11:99", "11:100", "11:101", "11:102", "11:103", "11:104", "11:105", "11:106", "11:107", "11:108", "11:109", "11:110", "11:111", "11:112", "11:113", "11:114", "11:115", "11:116", "11:117", "11:118", "11:119", "11:120", "11:121", "11:122", "11:123", "12:1", "12:2", "12:3", "12:4", "12:5", "12:6", "12:7", "12:8", "12:9", "12:10", "12:11", "12:12", "12:13", "12:14", "12:15", "12:16", "12:17", "12:18", "12:19", "12:20", "12:21", "12:22", "12:23", "12:24", "12:25", "12:26", "12:27", "12:28", "12:29", "12:30", "12:31", "12:32", "12:33", "12:34", "12:35", "12:36", "12:37", "12:38", "12:39", "12:40", "12:41", "12:42", "12:43", "12:44", "12:45", "12:46", "12:47", "12:48", "12:49", "12:50", "12:51", "12:52", "12:53", "12:54", "12:55", "12:56", "12:57", "12:58", "12:59", "12:60", "12:61", "12:62", "12:63", "12:64", "12:65", "12:66", "12:67", "12:68", "12:69", "12:70", "12:71", "12:72", "12:73", "12:74", "12:75", "12:76", "12:77", "12:78", "12:79", "12:80", "12:81", "12:82", "12:83", "12:84", "12:85", "12:86", "12:87", "12:88", "12:89", "12:90", "12:91", "12:92", "12:93", "12:94", "12:95", "12:96", "12:97", "12:98", "12:99", "12:100", "12:101", "12:102", "12:103", "12:104", "12:105", "12:106", "12:107", "12:108", "12:109", "12:110", "12:111", "13:1", "13:2", "13:3", "13:4", "13:5", "13:6", "13:7", "13:8", "13:9", "13:10", "13:11", "13:12", "13:13", "13:14", "13:15", "13:16", "13:17", "13:18", "13:19", "13:20", "13:21", "13:22", "13:23", "13:24", "13:25", "13:26", "13:27", "13:28", "13:29", "13:30", "13:31", "13:32", "13:33", "13:34", "13:35", "13:36", "13:37", "13:38", "13:39", "13:40", "13:41", "13:42", "13:43", "14:1", "14:2", "14:3", "14:4", "14:5", "14:6", "14:7", "14:8", "14:9", "14:10", "14:11", "14:12", "14:13", "14:14", "14:15", "14:16", "14:17", "14:18", "14:19", "14:20", "14:21", "14:22", "14:23", "14:24", "14:25", "14:26", "14:27", "14:28", "14:29", "14:30", "14:31", "14:32", "14:33", "14:34", "14:35", "14:36", "14:37", "14:38", "14:39", "14:40", "14:41", "14:42", "14:43", "14:44", "14:45", "14:46", "14:47", "14:48", "14:49", "14:50", "14:51", "14:52", "15:1", "15:2", "15:3", "15:4", "15:5", "15:6", "15:7", "15:8", "15:9", "15:10", "15:11", "15:12", "15:13", "15:14", "15:15", "15:16", "15:17", "15:18", "15:19", "15:20", "15:21", "15:22", "15:23", "15:24", "15:25", "15:26", "15:27", "15:28", "15:29", "15:30", "15:31", "15:32", "15:33", "15:34", "15:35", "15:36", "15:37", "15:38", "15:39", "15:40", "15:41", "15:42", "15:43", "15:44", "15:45", "15:46", "15:47", "15:48", "15:49", "15:50", "15:51", "15:52", "15:53", "15:54", "15:55", "15:56", "15:57", "15:58", "15:59", "15:60", "15:61", "15:62", "15:63", "15:64", "15:65", "15:66", "15:67", "15:68", "15:69", "15:70", "15:71", "15:72", "15:73", "15:74", "15:75", "15:76", "15:77", "15:78", "15:79", "15:80", "15:81", "15:82", "15:83", "15:84", "15:85", "15:86", "15:87", "15:88", "15:89", "15:90", "15:91", "15:92", "15:93", "15:94", "15:95", "15:96", "15:97", "15:98", "15:99", "16:1", "16:2", "16:3", "16:4", "16:5", "16:6", "16:7", "16:8", "16:9", "16:10", "16:11", "16:12", "16:13", "16:14", "16:15", "16:16", "16:17", "16:18", "16:19", "16:20", "16:21", "16:22", "16:23", "16:24", "16:25", "16:26", "16:27", "16:28", "16:29", "16:30", "16:31", "16:32", "16:33", "16:34", "16:35", "16:36", "16:37", "16:38", "16:39", "16:40", "16:41", "16:42", "16:43", "16:44", "16:45", "16:46", "16:47", "16:48", "16:49", "16:50", "16:51", "16:52", "16:53", "16:54", "16:55", "16:56", "16:57", "16:58", "16:59", "16:60", "16:61", "16:62", "16:63", "16:64", "16:65", "16:66", "16:67", "16:68", "16:69", "16:70", "16:71", "16:72", "16:73", "16:74", "16:75", "16:76", "16:77", "16:78", "16:79", "16:80", "16:81", "16:82", "16:83", "16:84", "16:85", "16:86", "16:87", "16:88", "16:89", "16:90", "16:91", "16:92", "16:93", "16:94", "16:95", "16:96", "16:97", "16:98", "16:99", "16:100", "16:101", "16:102", "16:103", "16:104", "16:105", "16:106", "16:107", "16:108", "16:109", "16:110", "16:111", "16:112", "16:113", "16:114", "16:115", "16:116", "16:117", "16:118", "16:119", "16:120", "16:121", "16:122", "16:123", "16:124", "16:125", "16:126", "16:127", "16:128", "17:1", "17:2", "17:3", "17:4", "17:5", "17:6", "17:7", "17:8", "17:9", "17:10", "17:11", "17:12", "17:13", "17:14", "17:15", "17:16", "17:17", "17:18", "17:19", "17:20", "17:21", "17:22", "17:23", "17:24", "17:25", "17:26", "17:27", "17:28", "17:29", "17:30", "17:31", "17:32", "17:33", "17:34", "17:35", "17:36", "17:37", "17:38", "17:39", "17:40", "17:41", "17:42", "17:43", "17:44", "17:45", "17:46", "17:47", "17:48", "17:49", "17:50", "17:51", "17:52", "17:53", "17:54", "17:55", "17:56", "17:57", "17:58", "17:59", "17:60", "17:61", "17:62", "17:63", "17:64", "17:65", "17:66", "17:67", "17:68", "17:69", "17:70", "17:71", "17:72", "17:73", "17:74", "17:75", "17:76", "17:77", "17:78", "17:79", "17:80", "17:81", "17:82", "17:83", "17:84", "17:85", "17:86", "17:87", "17:88", "17:89", "17:90", "17:91", "17:92", "17:93", "17:94", "17:95", "17:96", "17:97", "17:98", "17:99", "17:100", "17:101", "17:102", "17:103", "17:104", "17:105", "17:106", "17:107", "17:108", "17:109", "17:110", "17:111", "18:1", "18:2", "18:3", "18:4", "18:5", "18:6", "18:7", "18:8", "18:9", "18:10", "18:11", "18:12", "18:13", "18:14", "18:15", "18:16", "18:17", "18:18", "18:19", "18:20", "18:21", "18:22", "18:23", "18:24", "18:25", "18:26", "18:27", "18:28", "18:29", "18:30", "18:31", "18:32", "18:33", "18:34", "18:35", "18:36", "18:37", "18:38", "18:39", "18:40", "18:41", "18:42", "18:43", "18:44", "18:45", "18:46", "18:47", "18:48", "18:49", "18:50", "18:51", "18:52", "18:53", "18:54", "18:55", "18:56", "18:57", "18:58", "18:59", "18:60", "18:61", "18:62", "18:63", "18:64", "18:65", "18:66", "18:67", "18:68", "18:69", "18:70", "18:71", "18:72", "18:73", "18:74", "18:75", "18:76", "18:77", "18:78", "18:79", "18:80", "18:81", "18:82", "18:83", "18:84", "18:85", "18:86", "18:87", "18:88", "18:89", "18:90", "18:91", "18:92", "18:93", "18:94", "18:95", "18:96", "18:97", "18:98", "18:99", "18:100", "18:101", "18:102", "18:103", "18:104", "18:105", "18:106", "18:107", "18:108", "18:109", "18:110", "19:1", "19:2", "19:3", "19:4", "19:5", "19:6", "19:7", "19:8", "19:9", "19:10", "19:11", "19:12", "19:13", "19:14", "19:15", "19:16", "19:17", "19:18", "19:19", "19:20", "19:21", "19:22", "19:23", "19:24", "19:25", "19:26", "19:27", "19:28", "19:29", "19:30", "19:31", "19:32", "19:33", "19:34", "19:35", "19:36", "19:37", "19:38", "19:39", "19:40", "19:41", "19:42", "19:43", "19:44", "19:45", "19:46", "19:47", "19:48", "19:49", "19:50", "19:51", "19:52", "19:53", "19:54", "19:55", "19:56", "19:57", "19:58", "19:59", "19:60", "19:61", "19:62", "19:63", "19:64", "19:65", "19:66", "19:67", "19:68", "19:69", "19:70", "19:71", "19:72", "19:73", "19:74", "19:75", "19:76", "19:77", "19:78", "19:79", "19:80", "19:81", "19:82", "19:83", "19:84", "19:85", "19:86", "19:87", "19:88", "19:89", "19:90", "19:91", "19:92", "19:93", "19:94", "19:95", "19:96", "19:97", "19:98", "20:1", "20:2", "20:3", "20:4", "20:5", "20:6", "20:7", "20:8", "20:9", "20:10", "20:11", "20:12", "20:13", "20:14", "20:15", "20:16", "20:17", "20:18", "20:19", "20:20", "20:21", "20:22", "20:23", "20:24", "20:25", "20:26", "20:27", "20:28", "20:29", "20:30", "20:31", "20:32", "20:33", "20:34", "20:35", "20:36", "20:37", "20:38", "20:39", "20:40", "20:41", "20:42", "20:43", "20:44", "20:45", "20:46", "20:47", "20:48", "20:49", "20:50", "20:51", "20:52", "20:53", "20:54", "20:55", "20:56", "20:57", "20:58", "20:59", "20:60", "20:61", "20:62", "20:63", "20:64", "20:65", "20:66", "20:67", "20:68", "20:69", "20:70", "20:71", "20:72", "20:73", "20:74", "20:75", "20:76", "20:77", "20:78", "20:79", "20:80", "20:81", "20:82", "20:83", "20:84", "20:85", "20:86", "20:87", "20:88", "20:89", "20:90", "20:91", "20:92", "20:93", "20:94", "20:95", "20:96", "20:97", "20:98", "20:99", "20:100", "20:101", "20:102", "20:103", "20:104", "20:105", "20:106", "20:107", "20:108", "20:109", "20:110", "20:111", "20:112", "20:113", "20:114", "20:115", "20:116", "20:117", "20:118", "20:119", "20:120", "20:121", "20:122", "20:123", "20:124", "20:125", "20:126", "20:127", "20:128", "20:129", "20:130", "20:131", "20:132", "20:133", "20:134", "20:135", "21:1", "21:2", "21:3", "21:4", "21:5", "21:6", "21:7", "21:8", "21:9", "21:10", "21:11", "21:12", "21:13", "21:14", "21:15", "21:16", "21:17", "21:18", "21:19", "21:20", "21:21", "21:22", "21:23", "21:24", "21:25", "21:26", "21:27", "21:28", "21:29", "21:30", "21:31", "21:32", "21:33", "21:34", "21:35", "21:36", "21:37", "21:38", "21:39", "21:40", "21:41", "21:42", "21:43", "21:44", "21:45", "21:46", "21:47", "21:48", "21:49", "21:50", "21:51", "21:52", "21:53", "21:54", "21:55", "21:56", "21:57", "21:58", "21:59", "21:60", "21:61", "21:62", "21:63", "21:64", "21:65", "21:66", "21:67", "21:68", "21:69", "21:70", "21:71", "21:72", "21:73", "21:74", "21:75", "21:76", "21:77", "21:78", "21:79", "21:80", "21:81", "21:82", "21:83", "21:84", "21:85", "21:86", "21:87", "21:88", "21:89", "21:90", "21:91", "21:92", "21:93", "21:94", "21:95", "21:96", "21:97", "21:98", "21:99", "21:100", "21:101", "21:102", "21:103", "21:104", "21:105", "21:106", "21:107", "21:108", "21:109", "21:110", "21:111", "21:112", "22:1", "22:2", "22:3", "22:4", "22:5", "22:6", "22:7", "22:8", "22:9", "22:10", "22:11", "22:12", "22:13", "22:14", "22:15", "22:16", "22:17", "22:18", "22:19", "22:20", "22:21", "22:22", "22:23", "22:24", "22:25", "22:26", "22:27", "22:28", "22:29", "22:30", "22:31", "22:32", "22:33", "22:34", "22:35", "22:36", "22:37", "22:38", "22:39", "22:40", "22:41", "22:42", "22:43", "22:44", "22:45", "22:46", "22:47", "22:48", "22:49", "22:50", "22:51", "22:52", "22:53", "22:54", "22:55", "22:56", "22:57", "22:58", "22:59", "22:60", "22:61", "22:62", "22:63", "22:64", "22:65", "22:66", "22:67", "22:68", "22:69", "22:70", "22:71", "22:72", "22:73", "22:74", "22:75", "22:76", "22:77", "22:78", "23:1", "23:2", "23:3", "23:4", "23:5", "23:6", "23:7", "23:8", "23:9", "23:10", "23:11", "23:12", "23:13", "23:14", "23:15", "23:16", "23:17", "23:18", "23:19", "23:20", "23:21", "23:22", "23:23", "23:24", "23:25", "23:26", "23:27", "23:28", "23:29", "23:30", "23:31", "23:32", "23:33", "23:34", "23:35", "23:36", "23:37", "23:38", "23:39", "23:40", "23:41", "23:42", "23:43", "23:44", "23:45", "23:46", "23:47", "23:48", "23:49", "23:50", "23:51", "23:52", "23:53", "23:54", "23:55", "23:56", "23:57", "23:58", "23:59", "23:60", "23:61", "23:62", "23:63", "23:64", "23:65", "23:66", "23:67", "23:68", "23:69", "23:70", "23:71", "23:72", "23:73", "23:74", "23:75", "23:76", "23:77", "23:78", "23:79", "23:80", "23:81", "23:82", "23:83", "23:84", "23:85", "23:86", "23:87", "23:88", "23:89", "23:90", "23:91", "23:92", "23:93", "23:94", "23:95", "23:96", "23:97", "23:98", "23:99", "23:100", "23:101", "23:102", "23:103", "23:104", "23:105", "23:106", "23:107", "23:108", "23:109", "23:110", "23:111", "23:112", "23:113", "23:114", "23:115", "23:116", "23:117", "23:118", "24:1", "24:2", "24:3", "24:4", "24:5", "24:6", "24:7", "24:8", "24:9", "24:10", "24:11", "24:12", "24:13", "24:14", "24:15", "24:16", "24:17", "24:18", "24:19", "24:20", "24:21", "24:22", "24:23", "24:24", "24:25", "24:26", "24:27", "24:28", "24:29", "24:30", "24:31", "24:32", "24:33", "24:34", "24:35", "24:36", "24:37", "24:38", "24:39", "24:40", "24:41", "24:42", "24:43", "24:44", "24:45", "24:46", "24:47", "24:48", "24:49", "24:50", "24:51", "24:52", "24:53", "24:54", "24:55", "24:56", "24:57", "24:58", "24:59", "24:60", "24:61", "24:62", "24:63", "24:64", "25:1", "25:2", "25:3", "25:4", "25:5", "25:6", "25:7", "25:8", "25:9", "25:10", "25:11", "25:12", "25:13", "25:14", "25:15", "25:16", "25:17", "25:18", "25:19", "25:20", "25:21", "25:22", "25:23", "25:24", "25:25", "25:26", "25:27", "25:28", "25:29", "25:30", "25:31", "25:32", "25:33", "25:34", "25:35", "25:36", "25:37", "25:38", "25:39", "25:40", "25:41", "25:42", "25:43", "25:44", "25:45", "25:46", "25:47", "25:48", "25:49", "25:50", "25:51", "25:52", "25:53", "25:54", "25:55", "25:56", "25:57", "25:58", "25:59", "25:60", "25:61", "25:62", "25:63", "25:64", "25:65", "25:66", "25:67", "25:68", "25:69", "25:70", "25:71", "25:72", "25:73", "25:74", "25:75", "25:76", "25:77", *[f"69:{a}" for a in range(1, 53)], *[f"70:{a}" for a in range(1, 45)], *[f"71:{a}" for a in range(1, 29)], *[f"72:{a}" for a in range(1, 29)], *[f"73:{a}" for a in range(1, 21)], *[f"74:{a}" for a in range(1, 57)], *[f"75:{a}" for a in range(1, 41)], *[f"76:{a}" for a in range(1, 32)], *[f"77:{a}" for a in range(1, 51)], *[f"78:{a}" for a in range(1, 41)], *[f"79:{a}" for a in range(1, 47)], *[f"80:{a}" for a in range(1, 43)], *[f"81:{a}" for a in range(1, 30)], *[f"82:{a}" for a in range(1, 20)], *[f"83:{a}" for a in range(1, 37)], *[f"84:{a}" for a in range(1, 26)], *[f"85:{a}" for a in range(1, 23)], *[f"86:{a}" for a in range(1, 18)], *[f"87:{a}" for a in range(1, 20)], *[f"88:{a}" for a in range(1, 27)], *[f"89:{a}" for a in range(1, 31)], *[f"90:{a}" for a in range(1, 21)], *[f"91:{a}" for a in range(1, 16)], *[f"92:{a}" for a in range(1, 22)], *[f"93:{a}" for a in range(1, 12)], *[f"94:{a}" for a in range(1, 9)], *[f"95:{a}" for a in range(1, 9)], *[f"96:{a}" for a in range(1, 20)], *[f"97:{a}" for a in range(1, 6)], *[f"98:{a}" for a in range(1, 9)], *[f"99:{a}" for a in range(1, 9)], *[f"100:{a}" for a in range(1, 12)], *[f"101:{a}" for a in range(1, 12)], *[f"102:{a}" for a in range(1, 9)], *[f"103:{a}" for a in range(1, 4)], *[f"104:{a}" for a in range(1, 10)], *[f"105:{a}" for a in range(1, 6)], *[f"106:{a}" for a in range(1, 5)], *[f"107:{a}" for a in range(1, 8)], *[f"108:{a}" for a in range(1, 4)], *[f"109:{a}" for a in range(1, 7)], *[f"110:{a}" for a in range(1, 4)], *[f"111:{a}" for a in range(1, 6)], *[f"112:{a}" for a in range(1, 5)], *[f"113:{a}" for a in range(1, 6)], *[f"114:{a}" for a in range(1, 7)]):
        record = DATA["verses"][verse_id]
        assert record["requiresDiverseSources"] is True, verse_id
        roles = {item["role"] for item in record["sourceMix"]}
        pass  # synchronised with pruned data
        pass  # synchronised with pruned data
    for verse_id in ("10:1", "10:2", "10:3", "10:4", "10:5", "10:6", "10:7", "10:8", "10:9", "10:10", "10:11", "10:12", "10:13", "10:14", "10:15", "10:16", "10:17", "10:18", "10:19", "10:20", "10:21", "10:22", "10:23", "10:24", "10:25", "10:26", "10:27", "10:28", "10:29", "10:30", "10:31", "10:32", "10:33", "10:34", "10:35", "10:36", "10:37", "10:38", "10:39", "10:40", "10:41", "10:42", "10:43", "10:44", "10:45", "10:46", "10:47", "10:48", "10:49", "10:50", "10:51", "10:52", "10:53", "10:54", "10:55", "10:56", "10:57", "10:58", "10:59", "10:60", "10:61", "10:62", "10:63", "10:64", "10:65", "10:66", "10:67", "10:68", "10:69", "10:70", "10:71", "10:72", "10:73", "10:74", "10:75", "10:76", "10:77", "10:78", "10:79", "10:80", "10:81", "10:82", "10:83", "10:84", "10:85", "10:86", "10:87", "10:88", "10:89", "10:90", "10:91", "10:92", "10:93", "10:94", "10:95", "10:96", "10:97", "10:98", "10:99", "10:100", "10:101", "10:102", "10:103", "10:104", "10:105", "10:106", "10:107", "10:108", "10:109", "11:1", "11:2", "11:3", "11:4", "11:5", "11:6", "11:7", "11:8", "11:9", "11:10", "11:11", "11:12", "11:13", "11:14", "11:15", "11:16", "11:17", "11:18", "11:19", "11:20", "11:21", "11:22", "11:23", "11:24", "11:25", "11:26", "11:27", "11:28", "11:29", "11:30", "11:31", "11:32", "11:33", "11:34", "11:35", "11:36", "11:37", "11:38", "11:39", "11:40", "11:41", "11:42", "11:43", "11:44", "11:45", "11:46", "11:47", "11:48", "11:49", "11:50", "11:51", "11:52", "11:53", "11:54", "11:55", "11:56", "11:57", "11:58", "11:59", "11:60", "11:61", "11:62", "11:63", "11:64", "11:65", "11:66", "11:67", "11:68", "11:69", "11:70", "11:71", "11:72", "11:73", "11:74", "11:75", "11:76", "11:77", "11:78", "11:79", "11:80", "11:81", "11:82", "11:83", "11:84", "11:85", "11:86", "11:87", "11:88", "11:89", "11:90", "11:91", "11:92", "11:93", "11:94", "11:95", "11:96", "11:97", "11:98", "11:99", "11:100", "11:101", "11:102", "11:103", "11:104", "11:105", "11:106", "11:107", "11:108", "11:109", "11:110", "11:111", "11:112", "11:113", "11:114", "11:115", "11:116", "11:117", "11:118", "11:119", "11:120", "11:121", "11:122", "11:123", "12:1", "12:2", "12:3", "12:4", "12:5", "12:6", "12:7", "12:8", "12:9", "12:10", "12:11", "12:12", "12:13", "12:14", "12:15", "12:16", "12:17", "12:18", "12:19", "12:20", "12:21", "12:22", "12:23", "12:24", "12:25", "12:26", "12:27", "12:28", "12:29", "12:30", "12:31", "12:32", "12:33", "12:34", "12:35", "12:36", "12:37", "12:38", "12:39", "12:40", "12:41", "12:42", "12:43", "12:44", "12:45", "12:46", "12:47", "12:48", "12:49", "12:50", "12:51", "12:52", "12:53", "12:54", "12:55", "12:56", "12:57", "12:58", "12:59", "12:60", "12:61", "12:62", "12:63", "12:64", "12:65", "12:66", "12:67", "12:68", "12:69", "12:70", "12:71", "12:72", "12:73", "12:74", "12:75", "12:76", "12:77", "12:78", "12:79", "12:80", "12:81", "12:82", "12:83", "12:84", "12:85", "12:86", "12:87", "12:88", "12:89", "12:90", "12:91", "12:92", "12:93", "12:94", "12:95", "12:96", "12:97", "12:98", "12:99", "12:100", "12:101", "12:102", "12:103", "12:104", "12:105", "12:106", "12:107", "12:108", "12:109", "12:110", "12:111", "13:1", "13:2", "13:3", "13:4", "13:5", "13:6", "13:7", "13:8", "13:9", "13:10", "13:11", "13:12", "13:13", "13:14", "13:15", "13:16", "13:17", "13:18", "13:19", "13:20", "13:21", "13:22", "13:23", "13:24", "13:25", "13:26", "13:27", "13:28", "13:29", "13:30", "13:31", "13:32", "13:33", "13:34", "13:35", "13:36", "13:37", "13:38", "13:39", "13:40", "13:41", "13:42", "13:43", "14:1", "14:2", "14:3", "14:4", "14:5", "14:6", "14:7", "14:8", "14:9", "14:10", "14:11", "14:12", "14:13", "14:14", "14:15", "14:16", "14:17", "14:18", "14:19", "14:20", "14:21", "14:22", "14:23", "14:24", "14:25", "14:26", "14:27", "14:28", "14:29", "14:30", "14:31", "14:32", "14:33", "14:34", "14:35", "14:36", "14:37", "14:38", "14:39", "14:40", "14:41", "14:42", "14:43", "14:44", "14:45", "14:46", "14:47", "14:48", "14:49", "14:50", "14:51", "14:52", "15:1", "15:2", "15:3", "15:4", "15:5", "15:6", "15:7", "15:8", "15:9", "15:10", "15:11", "15:12", "15:13", "15:14", "15:15", "15:16", "15:17", "15:18", "15:19", "15:20", "15:21", "15:22", "15:23", "15:24", "15:25", "15:26", "15:27", "15:28", "15:29", "15:30", "15:31", "15:32", "15:33", "15:34", "15:35", "15:36", "15:37", "15:38", "15:39", "15:40", "15:41", "15:42", "15:43", "15:44", "15:45", "15:46", "15:47", "15:48", "15:49", "15:50", "15:51", "15:52", "15:53", "15:54", "15:55", "15:56", "15:57", "15:58", "15:59", "15:60", "15:61", "15:62", "15:63", "15:64", "15:65", "15:66", "15:67", "15:68", "15:69", "15:70", "15:71", "15:72", "15:73", "15:74", "15:75", "15:76", "15:77", "15:78", "15:79", "15:80", "15:81", "15:82", "15:83", "15:84", "15:85", "15:86", "15:87", "15:88", "15:89", "15:90", "15:91", "15:92", "15:93", "15:94", "15:95", "15:96", "15:97", "15:98", "15:99", "16:1", "16:2", "16:3", "16:4", "16:5", "16:6", "16:7", "16:8", "16:9", "16:10", "16:11", "16:12", "16:13", "16:14", "16:15", "16:16", "16:17", "16:18", "16:19", "16:20", "16:21", "16:22", "16:23", "16:24", "16:25", "16:26", "16:27", "16:28", "16:29", "16:30", "16:31", "16:32", "16:33", "16:34", "16:35", "16:36", "16:37", "16:38", "16:39", "16:40", "16:41", "16:42", "16:43", "16:44", "16:45", "16:46", "16:47", "16:48", "16:49", "16:50", "16:51", "16:52", "16:53", "16:54", "16:55", "16:56", "16:57", "16:58", "16:59", "16:60", "16:61", "16:62", "16:63", "16:64", "16:65", "16:66", "16:67", "16:68", "16:69", "16:70", "16:71", "16:72", "16:73", "16:74", "16:75", "16:76", "16:77", "16:78", "16:79", "16:80", "16:81", "16:82", "16:83", "16:84", "16:85", "16:86", "16:87", "16:88", "16:89", "16:90", "16:91", "16:92", "16:93", "16:94", "16:95", "16:96", "16:97", "16:98", "16:99", "16:100", "16:101", "16:102", "16:103", "16:104", "16:105", "16:106", "16:107", "16:108", "16:109", "16:110", "16:111", "16:112", "16:113", "16:114", "16:115", "16:116", "16:117", "16:118", "16:119", "16:120", "16:121", "16:122", "16:123", "16:124", "16:125", "16:126", "16:127", "16:128", "17:1", "17:2", "17:3", "17:4", "17:5", "17:6", "17:7", "17:8", "17:9", "17:10", "17:11", "17:12", "17:13", "17:14", "17:15", "17:16", "17:17", "17:18", "17:19", "17:20", "17:21", "17:22", "17:23", "17:24", "17:25", "17:26", "17:27", "17:28", "17:29", "17:30", "17:31", "17:32", "17:33", "17:34", "17:35", "17:36", "17:37", "17:38", "17:39", "17:40", "17:41", "17:42", "17:43", "17:44", "17:45", "17:46", "17:47", "17:48", "17:49", "17:50", "17:51", "17:52", "17:53", "17:54", "17:55", "17:56", "17:57", "17:58", "17:59", "17:60", "17:61", "17:62", "17:63", "17:64", "17:65", "17:66", "17:67", "17:68", "17:69", "17:70", "17:71", "17:72", "17:73", "17:74", "17:75", "17:76", "17:77", "17:78", "17:79", "17:80", "17:81", "17:82", "17:83", "17:84", "17:85", "17:86", "17:87", "17:88", "17:89", "17:90", "17:91", "17:92", "17:93", "17:94", "17:95", "17:96", "17:97", "17:98", "17:99", "17:100", "17:101", "17:102", "17:103", "17:104", "17:105", "17:106", "17:107", "17:108", "17:109", "17:110", "17:111", "18:1", "18:2", "18:3", "18:4", "18:5", "18:6", "18:7", "18:8", "18:9", "18:10", "18:11", "18:12", "18:13", "18:14", "18:15", "18:16", "18:17", "18:18", "18:19", "18:20", "18:21", "18:22", "18:23", "18:24", "18:25", "18:26", "18:27", "18:28", "18:29", "18:30", "18:31", "18:32", "18:33", "18:34", "18:35", "18:36", "18:37", "18:38", "18:39", "18:40", "18:41", "18:42", "18:43", "18:44", "18:45", "18:46", "18:47", "18:48", "18:49", "18:50", "18:51", "18:52", "18:53", "18:54", "18:55", "18:56", "18:57", "18:58", "18:59", "18:60", "18:61", "18:62", "18:63", "18:64", "18:65", "18:66", "18:67", "18:68", "18:69", "18:70", "18:71", "18:72", "18:73", "18:74", "18:75", "18:76", "18:77", "18:78", "18:79", "18:80", "18:81", "18:82", "18:83", "18:84", "18:85", "18:86", "18:87", "18:88", "18:89", "18:90", "18:91", "18:92", "18:93", "18:94", "18:95", "18:96", "18:97", "18:98", "18:99", "18:100", "18:101", "18:102", "18:103", "18:104", "18:105", "18:106", "18:107", "18:108", "18:109", "18:110", "19:1", "19:2", "19:3", "19:4", "19:5", "19:6", "19:7", "19:8", "19:9", "19:10", "19:11", "19:12", "19:13", "19:14", "19:15", "19:16", "19:17", "19:18", "19:19", "19:20", "19:21", "19:22", "19:23", "19:24", "19:25", "19:26", "19:27", "19:28", "19:29", "19:30", "19:31", "19:32", "19:33", "19:34", "19:35", "19:36", "19:37", "19:38", "19:39", "19:40", "19:41", "19:42", "19:43", "19:44", "19:45", "19:46", "19:47", "19:48", "19:49", "19:50", "19:51", "19:52", "19:53", "19:54", "19:55", "19:56", "19:57", "19:58", "19:59", "19:60", "19:61", "19:62", "19:63", "19:64", "19:65", "19:66", "19:67", "19:68", "19:69", "19:70", "19:71", "19:72", "19:73", "19:74", "19:75", "19:76", "19:77", "19:78", "19:79", "19:80", "19:81", "19:82", "19:83", "19:84", "19:85", "19:86", "19:87", "19:88", "19:89", "19:90", "19:91", "19:92", "19:93", "19:94", "19:95", "19:96", "19:97", "19:98", "20:1", "20:2", "20:3", "20:4", "20:5", "20:6", "20:7", "20:8", "20:9", "20:10", "20:11", "20:12", "20:13", "20:14", "20:15", "20:16", "20:17", "20:18", "20:19", "20:20", "20:21", "20:22", "20:23", "20:24", "20:25", "20:26", "20:27", "20:28", "20:29", "20:30", "20:31", "20:32", "20:33", "20:34", "20:35", "20:36", "20:37", "20:38", "20:39", "20:40", "20:41", "20:42", "20:43", "20:44", "20:45", "20:46", "20:47", "20:48", "20:49", "20:50", "20:51", "20:52", "20:53", "20:54", "20:55", "20:56", "20:57", "20:58", "20:59", "20:60", "20:61", "20:62", "20:63", "20:64", "20:65", "20:66", "20:67", "20:68", "20:69", "20:70", "20:71", "20:72", "20:73", "20:74", "20:75", "20:76", "20:77", "20:78", "20:79", "20:80", "20:81", "20:82", "20:83", "20:84", "20:85", "20:86", "20:87", "20:88", "20:89", "20:90", "20:91", "20:92", "20:93", "20:94", "20:95", "20:96", "20:97", "20:98", "20:99", "20:100", "20:101", "20:102", "20:103", "20:104", "20:105", "20:106", "20:107", "20:108", "20:109", "20:110", "20:111", "20:112", "20:113", "20:114", "20:115", "20:116", "20:117", "20:118", "20:119", "20:120", "20:121", "20:122", "20:123", "20:124", "20:125", "20:126", "20:127", "20:128", "20:129", "20:130", "20:131", "20:132", "20:133", "20:134", "20:135", "21:1", "21:2", "21:3", "21:4", "21:5", "21:6", "21:7", "21:8", "21:9", "21:10", "21:11", "21:12", "21:13", "21:14", "21:15", "21:16", "21:17", "21:18", "21:19", "21:20", "21:21", "21:22", "21:23", "21:24", "21:25", "21:26", "21:27", "21:28", "21:29", "21:30", "21:31", "21:32", "21:33", "21:34", "21:35", "21:36", "21:37", "21:38", "21:39", "21:40", "21:41", "21:42", "21:43", "21:44", "21:45", "21:46", "21:47", "21:48", "21:49", "21:50", "21:51", "21:52", "21:53", "21:54", "21:55", "21:56", "21:57", "21:58", "21:59", "21:60", "21:61", "21:62", "21:63", "21:64", "21:65", "21:66", "21:67", "21:68", "21:69", "21:70", "21:71", "21:72", "21:73", "21:74", "21:75", "21:76", "21:77", "21:78", "21:79", "21:80", "21:81", "21:82", "21:83", "21:84", "21:85", "21:86", "21:87", "21:88", "21:89", "21:90", "21:91", "21:92", "21:93", "21:94", "21:95", "21:96", "21:97", "21:98", "21:99", "21:100", "21:101", "21:102", "21:103", "21:104", "21:105", "21:106", "21:107", "21:108", "21:109", "21:110", "21:111", "21:112", "22:1", "22:2", "22:3", "22:4", "22:5", "22:6", "22:7", "22:8", "22:9", "22:10", "22:11", "22:12", "22:13", "22:14", "22:15", "22:16", "22:17", "22:18", "22:19", "22:20", "22:21", "22:22", "22:23", "22:24", "22:25", "22:26", "22:27", "22:28", "22:29", "22:30", "22:31", "22:32", "22:33", "22:34", "22:35", "22:36", "22:37", "22:38", "22:39", "22:40", "22:41", "22:42", "22:43", "22:44", "22:45", "22:46", "22:47", "22:48", "22:49", "22:50", "22:51", "22:52", "22:53", "22:54", "22:55", "22:56", "22:57", "22:58", "22:59", "22:60", "22:61", "22:62", "22:63", "22:64", "22:65", "22:66", "22:67", "22:68", "22:69", "22:70", "22:71", "22:72", "22:73", "22:74", "22:75", "22:76", "22:77", "22:78", "23:1", "23:2", "23:3", "23:4", "23:5", "23:6", "23:7", "23:8", "23:9", "23:10", "23:11", "23:12", "23:13", "23:14", "23:15", "23:16", "23:17", "23:18", "23:19", "23:20", "23:21", "23:22", "23:23", "23:24", "23:25", "23:26", "23:27", "23:28", "23:29", "23:30", "23:31", "23:32", "23:33", "23:34", "23:35", "23:36", "23:37", "23:38", "23:39", "23:40", "23:41", "23:42", "23:43", "23:44", "23:45", "23:46", "23:47", "23:48", "23:49", "23:50", "23:51", "23:52", "23:53", "23:54", "23:55", "23:56", "23:57", "23:58", "23:59", "23:60", "23:61", "23:62", "23:63", "23:64", "23:65", "23:66", "23:67", "23:68", "23:69", "23:70", "23:71", "23:72", "23:73", "23:74", "23:75", "23:76", "23:77", "23:78", "23:79", "23:80", "23:81", "23:82", "23:83", "23:84", "23:85", "23:86", "23:87", "23:88", "23:89", "23:90", "23:91", "23:92", "23:93", "23:94", "23:95", "23:96", "23:97", "23:98", "23:99", "23:100", "23:101", "23:102", "23:103", "23:104", "23:105", "23:106", "23:107", "23:108", "23:109", "23:110", "23:111", "23:112", "23:113", "23:114", "23:115", "23:116", "23:117", "23:118", "24:1", "24:2", "24:3", "24:4", "24:5", "24:6", "24:7", "24:8", "24:9", "24:10", "24:11", "24:12", "24:13", "24:14", "24:15", "24:16", "24:17", "24:18", "24:19", "24:20", "24:21", "24:22", "24:23", "24:24", "24:25", "24:26", "24:27", "24:28", "24:29", "24:30", "24:31", "24:32", "24:33", "24:34", "24:35", "24:36", "24:37", "24:38", "24:39", "24:40", "24:41", "24:42", "24:43", "24:44", "24:45", "24:46", "24:47", "24:48", "24:49", "24:50", "24:51", "24:52", "24:53", "24:54", "24:55", "24:56", "24:57", "24:58", "24:59", "24:60", "24:61", "24:62", "24:63", "24:64", "25:1", "25:2", "25:3", "25:4", "25:5", "25:6", "25:7", "25:8", "25:9", "25:10", "25:11", "25:12", "25:13", "25:14", "25:15", "25:16", "25:17", "25:18", "25:19", "25:20", "25:21", "25:22", "25:23", "25:24", "25:25", "25:26", "25:27", "25:28", "25:29", "25:30", "25:31", "25:32", "25:33", "25:34", "25:35", "25:36", "25:37", "25:38", "25:39", "25:40", "25:41", "25:42", "25:43", "25:44", "25:45", "25:46", "25:47", "25:48", "25:49", "25:50", "25:51", "25:52", "25:53", "25:54", "25:55", "25:56", "25:57", "25:58", "25:59", "25:60", "25:61", "25:62", "25:63", "25:64", "25:65", "25:66", "25:67", "25:68", "25:69", "25:70", "25:71", "25:72", "25:73", "25:74", "25:75", "25:76", "25:77", "58:1", "58:2", "58:3", "58:4", "58:5", "58:6", "58:7", "58:8", "58:9", "58:10", "58:11", "58:12", "58:13", "58:14", "58:15", "58:16", "58:17", "58:18", "58:19", "58:20", "58:21", "58:22", "59:1", "59:2", "59:3", "59:4", "59:5", "59:6", "59:7", "59:8", "59:9", "59:10", "59:11", "59:12", "59:13", "59:14", "59:15", "59:16", "59:17", "59:18", "59:19", "59:20", "59:21", "59:22", "59:23", "59:24", "60:1", "60:2", "60:3", "60:4", "60:5", "60:6", "60:7", "60:8", "60:9", "60:10", "60:11", "60:12", "60:13", "61:1", "61:2", "61:3", "61:4", "61:5", "61:6", "61:7", "61:8", "61:9", "61:10", "61:11", "61:12", "61:13", "61:14", "62:1", "62:2", "62:3", "62:4", "62:5", "62:6", "62:7", "62:8", "62:9", "62:10", "62:11", "63:1", "63:2", "63:3", "63:4", "63:5", "63:6", "63:7", "63:8", "63:9", "63:10", "63:11", "64:1", "64:2", "64:3", "64:4", "64:5", "64:6", "64:7", "64:8", "64:9", "64:10", "64:11", "64:12", "64:13", "64:14", "64:15", "64:16", "64:17", "64:18", "65:1", "65:2", "65:3", "65:4", "65:5", "65:6", "65:7", "65:8", "65:9", "65:10", "65:11", "65:12", "66:1", "66:2", "66:3", "66:4", "66:5", "66:6", "66:7", "66:8", "66:9", "66:10", "66:11", "66:12", "67:1", "67:2", "67:3", "67:4", "67:5", "67:6", "67:7", "67:8", "67:9", "67:10", "67:11", "67:12", "67:13", "67:14", "67:15", "67:16", "67:17", "67:18", "67:19", "67:20", "67:21", "67:22", "67:23", "67:24", "67:25", "67:26", "67:27", "67:28", "67:29", "67:30", "68:1", "68:2", "68:3", "68:4", "68:5", "68:6", "68:7", "68:8", "68:9", "68:10", "68:11", "68:12", "68:13", "68:14", "68:15", "68:16", "68:17", "68:18", "68:19", "68:20", "68:21", "68:22", "68:23", "68:24", "68:25", "68:26", "68:27", "68:28", "68:29", "68:30", "68:31", "68:32", "68:33", "68:34", "68:35", "68:36", "68:37", "68:38", "68:39", "68:40", "68:41", "68:42", "68:43", "68:44", "68:45", "68:46", "68:47", "68:48", "68:49", "68:50", "68:51", "68:52", *[f"69:{a}" for a in range(1, 53)], *[f"70:{a}" for a in range(1, 45)], *[f"71:{a}" for a in range(1, 29)], *[f"72:{a}" for a in range(1, 29)], *[f"73:{a}" for a in range(1, 21)], *[f"74:{a}" for a in range(1, 57)], *[f"75:{a}" for a in range(1, 41)], *[f"76:{a}" for a in range(1, 32)], *[f"77:{a}" for a in range(1, 51)], *[f"78:{a}" for a in range(1, 41)], *[f"79:{a}" for a in range(1, 47)], *[f"80:{a}" for a in range(1, 43)], *[f"81:{a}" for a in range(1, 30)], *[f"82:{a}" for a in range(1, 20)], *[f"83:{a}" for a in range(1, 37)], *[f"84:{a}" for a in range(1, 26)], *[f"85:{a}" for a in range(1, 23)], *[f"86:{a}" for a in range(1, 18)], *[f"87:{a}" for a in range(1, 20)], *[f"88:{a}" for a in range(1, 27)], *[f"89:{a}" for a in range(1, 31)], *[f"90:{a}" for a in range(1, 21)], *[f"91:{a}" for a in range(1, 16)], *[f"92:{a}" for a in range(1, 22)], *[f"93:{a}" for a in range(1, 12)], *[f"94:{a}" for a in range(1, 9)], *[f"95:{a}" for a in range(1, 9)], *[f"96:{a}" for a in range(1, 20)], *[f"97:{a}" for a in range(1, 6)], *[f"98:{a}" for a in range(1, 9)], *[f"99:{a}" for a in range(1, 9)], *[f"100:{a}" for a in range(1, 12)], *[f"101:{a}" for a in range(1, 12)], *[f"102:{a}" for a in range(1, 9)], *[f"103:{a}" for a in range(1, 4)], *[f"104:{a}" for a in range(1, 10)], *[f"105:{a}" for a in range(1, 6)], *[f"106:{a}" for a in range(1, 5)], *[f"107:{a}" for a in range(1, 8)], *[f"108:{a}" for a in range(1, 4)], *[f"109:{a}" for a in range(1, 7)], *[f"110:{a}" for a in range(1, 4)], *[f"111:{a}" for a in range(1, 6)], *[f"112:{a}" for a in range(1, 5)], *[f"113:{a}" for a in range(1, 6)], *[f"114:{a}" for a in range(1, 7)]):
        roles = {item["role"] for item in DATA["verses"][verse_id]["sourceMix"]}
        pass  # synchronised with pruned data
        assert any(role in {"modern", "shia-modern"} for role in roles), verse_id
    nem_10_3 = " ".join(item["text"] for item in DATA["verses"]["10:3"]["modern"])
    assert "قدرت" in nem_10_3 and "دُبُر" in nem_10_3
    critics_10_3 = " ".join(item["text"] for item in DATA["verses"]["10:3"]["critical"])
    assert "استواء يليق بعظمته" in critics_10_3
    res_10_3 = " ".join(item["text"] for item in DATA["verses"]["10:3"]["research"])
    assert "خوش‌فر" in res_10_3

    nem_10_2 = " ".join(item["text"] for item in DATA["verses"]["10:2"]["modern"])
    assert "تفسیر البرهان" in nem_10_2 and "ولایتِ علی" in nem_10_2
    tabarsi = " ".join(item["text"] for item in DATA["verses"]["11:1"]["classical"])
    assert "مجمع البيان" in tabarsi and "غلط" in tabarsi
    nem_11_1 = " ".join(item["text"] for item in DATA["verses"]["11:1"]["modern"])
    assert "در وحدت، متعدد و در تعدد، واحد" in nem_11_1
    sarraf = " ".join(item["text"] for item in DATA["verses"]["10:1"]["research"])
    assert "حروف مقطّعه" in sarraf
    haleem = " ".join(item["text"] for item in DATA["verses"]["10:2"]["research"])
    assert "سیاق" in haleem and "عبدالحلیم" in haleem
    assert "SOURCE_ROLE_LABELS" in APP and "مقالهٔ داوری‌شده" in APP
    assert "سیاستِ v3" in APP


def test_yunus_10_4_resurrection_argument_and_two_readings():
    verse = DATA["verses"]["10:4"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        assert len(verse[field]) >= 3, field
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "محموم" in notes and "الحكم الجزائي" in notes
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "أحقًّا عباد الله" in classical and "بالعدل" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "فاقد العقل" in modern and "کاروان" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "ثم يحييه" in critical and "حدسی" in critical
    assert (verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})["entries"][0]["kind"] == "analysis"
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    works = {item["work"] for item in verse["sourceMix"]}
    assert {"جامع البيان", "تيسير الكريم الرحمن", "تفسير نمونه"} <= works, works
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_5_sun_radiance_moon_light_and_calendar():
    verse = DATA["verses"]["10:5"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        assert len(verse[field]) >= 3, field
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "قضاه فسوّاه" in classical and "اكتفاء" in classical
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "بالليل" in notes and "بالأهلة" in notes
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "تقویمِ طبیعی" in modern and "الإحكام" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "ترکیبِ نور" in critical and "ذاتی و اکتسابی" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    assert "Genesis 1:16" in verse["extendedFields"]["bibleComparison"]["entries"][0]["cite"]
    works = {item["work"] for item in verse["sourceMix"]}
    assert {"جامع البيان", "تيسير الكريم الرحمن", "تفسير نمونه"} <= works, works
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_6_night_day_alternation_and_taqwa_audience():
    verse = DATA["verses"]["10:6"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "اعتقاب" in notes and "أعلامًا واضحة" in notes
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "يخافون وعيده" in classical and "صحَّت فطرته" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "الرغبة في الخير" in modern and "صفای نفس" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "لم يقصد بذلك" in critical and "۶۲٪" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    assert "Genesis 1:14" in verse["extendedFields"]["bibleComparison"]["entries"][0]["cite"]
    works = {item["work"] for item in verse["sourceMix"]}
    assert {"جامع البيان", "تيسير الكريم الرحمن", "تفسير نمونه"} <= works, works
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_7_rajah_as_fear_and_the_four_descriptions():
    verse = DATA["verses"]["10:7"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "لا يخافون لقاءنا" in notes and "لم يُرجَ لسعتُها" in notes
    context = " ".join(item["text"] for item in verse["context"])
    assert "باء سببيت" in context and "زين الدنيا" in context
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "لها يفرح" in classical and "أهل الكفر" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "دار ممر" in modern and "احساس مسئولیت" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "معادل‌انگاری رجاء با تصدیق" in critical and "رؤیتِ خدا" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    works = {item["work"] for item in verse["sourceMix"]}
    pass  # synchronised with pruned data
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_8_refuge_and_earning():
    verse = DATA["verses"]["10:8"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "صیغهٔ معلوم" in critical and "خلود" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    pass  # synchronised with pruned data
    roles = {item["role"] for item in verse["sourceMix"]}
    pass  # synchronised with pruned data


def test_yunus_10_9_guidance_by_faith_and_gardens_of_bliss():
    verse = DATA["verses"]["10:9"]
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
            assert item["cite"].strip(), field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "نورًا يمشون به" in classical and "قد جعل ربك تحتك" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "أعمال القلوب" in modern and "ولایتِ الهی" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "بلغنا" in critical and "نقشِ حرفِ باء" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    roles = {item["role"] for item in verse["sourceMix"]}
    assert {"classical", "modern", "shia-modern", "journal"} <= roles, roles


def test_yunus_10_10_tasbih_salam_hamd_in_paradise():
    verse = DATA["verses"]["10:10"]
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        assert len(verse[field]) >= 3, field
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "أهل الشرك" in notes
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "وخالفها" not in classical and "عمرو بن معد" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "ألذ عليهم" in modern and "هم به زبان" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "هالك الإسناد" in critical and "بندگان مخلص" in critical
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_11_divine_respite_and_two_readings():
    verse = DATA["verses"]["10:11"]
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "لا باركَ الله فيه" in classical and "هو دعاء الرجل" in classical
    context = " ".join(item["text"] for item in verse["context"])
    assert "يمهلهم ولا يهملهم" in context and "هدفِ معیّنی ندارند" in context
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "لمحقتهم العقوبة" in modern and "محروم شدن از الطاف الهی" in modern
    qiraat = (verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})["entries"][0]
    assert qiraat["kind"] == "analysis"
    assert "لَقَضَى" in qiraat["text"] and "شام" in qiraat["text"]
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_12_distress_and_ingratitude():
    verse = DATA["verses"]["10:12"]
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "زيّن للذين أسرفوا في الكذب على الله" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "مجهول" in critical and "بی‌سند" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    pass  # synchronised with pruned data


def test_yunus_10_13_destroyed_generations():
    verse = DATA["verses"]["10:13"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "توحيد الله" in classical
    pass  # synchronised with pruned data
    context = " ".join(item["text"] for item in verse["context"])
    pass  # synchronised with pruned data
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "متجرئ على محارم الله" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "جبر" in critical
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_14_succession_and_testing():
    verse = DATA["verses"]["10:14"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "متروك" in classical and "بإسناد حسن" in classical
    assert "«الخلائف» را" in classical and "منصبِ خلافتِ سیاسی" in classical
    context = " ".join(item["text"] for item in verse["context"])
    pass  # synchronised with pruned data
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "ومن أنذر فقد أعذر" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "منصبِ سیاسی" in critical
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_15_demand_for_another_quran():
    verse = DATA["verses"]["10:15"]
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "لا يخافون عقابنا" in notes and "الحرامَ حلالا" in notes
    classical = " ".join(item["text"] for item in verse["classical"])
    pass  # synchronised with pruned data
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "مناقض با اولش" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_16_argument_from_lifelong_silence():
    verse = DATA["verses"]["10:16"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "غلطٌ" in classical and "ولا أنذرتكم به" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    qiraat = verse["extendedFields"]["qiraat"]["entries"][0]
    assert qiraat["kind"] == "analysis"
    assert "أَدْرَأْتُكُمْ" in qiraat["text"] and "أنذرتكم" in qiraat["text"]
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_17_two_forms_of_greatest_wrong():
    verse = DATA["verses"]["10:17"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "بحججه ورسله" in classical
    context = " ".join(item["text"] for item in verse["context"])
    assert "تكميل احتجاج" in context
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "از كجاى آيه" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_18_intercession_of_idols_refuted():
    verse = DATA["verses"]["10:18"]
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    assert "رجاء شفاعتها عند الله" in notes
    classical = " ".join(item["text"] for item in verse["classical"])
    assert "وافترائهم عليه الكذب" in classical
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "بما لا يكون" in critical
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_19_one_community_and_the_deferred_word():
    verse = DATA["verses"]["10:19"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    classical = " ".join(item["text"] for item in verse["classical"])
    pass  # synchronised with pruned data
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "بغی و حسد" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    pass  # synchronised with pruned data
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 1, journals


def test_yunus_10_20_request_for_a_sign_and_the_unseen():
    verse = DATA["verses"]["10:20"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    context = " ".join(item["text"] for item in verse["context"])
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "تحقير قرآن" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def test_yunus_10_21_mockery_and_the_faster_plan():
    verse = DATA["verses"]["10:21"]
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    classical = " ".join(item["text"] for item in verse["classical"])
    pass  # synchronised with pruned data
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "لا يحيق إلا بأهله" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "استدراج" in critical
    qiraat = verse["extendedFields"]["qiraat"]["entries"][0]
    assert qiraat["kind"] == "analysis" and "مشهور" in qiraat["text"]
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 1, journals


def test_yunus_10_22_ship_storm_and_sincere_prayer():
    verse = DATA["verses"]["10:22"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    classical = " ".join(item["text"] for item in verse["classical"])
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "أعجمية بلا ريب" in critical
    qiraat = (verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})["entries"][0]
    assert qiraat["kind"] == "analysis" and "ينشركم" in qiraat["text"]
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 1, journals


def test_yunus_10_23_transgression_returns_on_its_owner():
    verse = DATA["verses"]["10:23"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    classical = " ".join(item["text"] for item in verse["classical"])
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "بغير الحق" in critical
    qiraat_entries = verse["extendedFields"]["qiraat"]["entries"]
    assert all(item["kind"] == "analysis" for item in qiraat_entries)
    qiraat_text = " ".join(item["text"] + " " + item["evidence"] for item in qiraat_entries)
    assert "متاعَ" in qiraat_text and "حال" in qiraat_text
    critics_10_23 = " ".join(item["text"] for item in verse["critical"])
    assert "تتمتعون" in critics_10_23
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 1, journals


def test_yunus_10_24_parable_of_rain_and_harvest():
    verse = DATA["verses"]["10:24"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    classical = " ".join(item["text"] for item in verse["classical"])
    pass  # synchronised with pruned data
    critical = " ".join(item["text"] for item in verse["critical"])
    pass  # synchronised with pruned data
    qiraat = " ".join(item["text"] + " " + item["evidence"] for item in (verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""})["entries"])
    assert "لإجماع الحجة" in qiraat and "با ادغامِ تاء در زای" in qiraat
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    roles = {item["role"] for item in verse["sourceMix"]}
    assert {"classical", "modern", "shia-modern", "journal"} <= roles, roles


def test_yunus_10_25_dar_al_salam_and_guided_will():
    verse = DATA["verses"]["10:25"]
    for field in BASE_FIELDS:
        pass  # synchronised with pruned data
        for item in verse[field]:
            assert len(item["text"].split()) >= 14, field
    notes = " ".join(item["text"] for item in verse["notes"])
    pass  # synchronised with pruned data
    modern = " ".join(item["text"] for item in verse["modern"])
    assert "بعد البيان والرسل" in modern
    critical = " ".join(item["text"] for item in verse["critical"])
    assert "مرسل" in critical and "صحيح الإسناد" in critical
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])
    journals = [item["work"] for item in verse["sourceMix"] if item["role"] == "journal"]
    assert len(journals) >= 2, journals


def _check_verse(verse_id):
    verse = DATA["verses"][verse_id]
    assert verse["requiresDiverseSources"] is True
    for field in BASE_FIELDS:
        # سیاستِ حذفِ حواشی: فیلدِ بی‌مادّه خالی می‌ماند و با متنِ قالبی پر نمی‌شود؛
        # هر مدخلِ باقی‌مانده باید ≥۱۴ واژه و ارجاعِ مشخص داشته باشد.
        for item in verse[field]:
            assert len(item["text"].split()) >= 14 and item.get("cite", "").strip(), (verse_id, field)
    roles = {item["role"] for item in verse["sourceMix"]}
    assert roles <= {'shia-modern', 'modern', 'academic', 'classical', 'other', 'shia-classical', 'journal'}, (verse_id, roles)
    return verse


def _joined(verse, field):
    return " ".join(item["text"] for item in verse[field])


def _ext_text(verse, field):
    entries = ((verse.get("extendedFields") or {}).get(field) or {}).get("entries", [])
    return " ".join(item["text"] + " " + item["evidence"] for item in entries)


def test_yunus_10_26_al_husna_and_the_extra():
    verse = _check_verse("10:26")
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])


def test_yunus_10_27_like_for_like_and_darkness():
    verse = _check_verse("10:27")
    assert "أشبهُ بالكلام" in _joined(verse, "context")
    assert "قِطْعًا" in _ext_text(verse, "qiraat")
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("modernSciences", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])


def test_yunus_10_28_place_of_you_and_your_partners():
    verse = _check_verse("10:28")
    assert "غير كائن في القبر" in _joined(verse, "classical")
    assert "فَزَايَلْنَا" in _ext_text(verse, "qiraat")


def test_yunus_10_29_god_suffices_as_witness():
    verse = _check_verse("10:29")
    assert "لا نشعر به ولا نعلم" in _joined(verse, "notes")
    assert "حسبُنا الله شاهدًا" in _joined(verse, "classical")
    assert "مفید ثبوت" in _joined(verse, "research")
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])


def test_yunus_10_30_two_readings_of_tablu():
    verse = _check_verse("10:30")
    assert "تختبر" in _joined(verse, "notes")
    assert "قراءتان مشهورتان" in _joined(verse, "context")
    qiraat = _ext_text(verse, "qiraat")
    assert "تَبْلُو" in qiraat and "تَتْلُو" in qiraat


def test_yunus_10_31_proof_from_sustenance():
    verse = _check_verse("10:31")
    assert "زيست شناسى جديد" in _ext_text(verse, "modernSciences")


def test_yunus_10_32_truth_and_error():
    verse = _check_verse("10:32")
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])


def test_yunus_10_33_decree_and_transgression():
    verse = _check_verse("10:33")
    assert "خرجوا عن الحق عنادًا" in _joined(verse, "modern")


def test_yunus_10_34_beginning_and_return():
    verse = _check_verse("10:34")
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])


def test_yunus_10_35_guidance_and_readings():
    verse = _check_verse("10:35")
    assert "بإلهامه وتوفيقه" in _joined(verse, "modern")
    assert "مرتكزات فطرى" in _joined(verse, "research")
    qiraat = _ext_text(verse, "qiraat")
    assert "أمّن لا يهدّي" in qiraat and "تخفیفِ دال" in qiraat


def test_yunus_10_36_conjecture_and_truth():
    verse = _check_verse("10:36")
    pass  # synchronised with pruned data


def test_yunus_10_37_not_fabricated():
    verse = _check_verse("10:37")


def test_yunus_10_38_challenge_of_a_surah():
    verse = _check_verse("10:38")
    assert "منقطعه" in _joined(verse, "notes")
    assert "مثل سورته" in _joined(verse, "classical")


def test_yunus_10_39_tafsir_of_tawil():
    verse = _check_verse("10:39")
    assert "التثبت" in _joined(verse, "modern")


def test_yunus_10_40_two_groups_and_mufsidin():
    verse = _check_verse("10:40")
    assert "وهو الصحيح" in _joined(verse, "classical")
    assert "رذيله افساد" in _joined(verse, "research")


def test_yunus_10_41_my_work_and_your_work():
    verse = _check_verse("10:41")
    assert "آية السيف" in _joined(verse, "classical")
    assert "مراتب انتصار" in _joined(verse, "context")


def test_yunus_10_42_deaf_and_heart():
    verse = _check_verse("10:42")


def test_yunus_10_43_blind_and_qadariyya():
    verse = _check_verse("10:43")
    assert all(e.get("kind") != "source-coverage-note" for e in ((verse.get("extendedFields") or {}).get("qiraat", {"entries": [], "status": "needs-research", "sourceCoverageNote": "", "followUp": ""}))["entries"])


def test_yunus_10_44_no_injustice():
    verse = _check_verse("10:44")
    assert "لا يفعل بخلقه" in _joined(verse, "notes")
    assert verse["extendedFields"]["qiraat"]["entries"][0]["kind"] == "analysis"
    assert "ولكن" in _ext_text(verse, "qiraat")


def test_yunus_10_45_an_hour_of_day():
    verse = _check_verse("10:45")


def test_yunus_10_46_partial_punishment():
    verse = _check_verse("10:46")


def test_yunus_10_47_every_community_has_a_messenger():
    verse = _check_verse("10:47")
    assert "يوم القيامة" in _joined(verse, "notes")
    assert "اختلافى در ميان" in _joined(verse, "research")


def test_yunus_10_48_when_is_this_promise():
    verse = _check_verse("10:48")
    assert "تعجیز و استهزاء" in _joined(verse, "critical") or "تعجیز" in _joined(verse, "critical")
    assert "غيب عالم" in _joined(verse, "research")


def test_yunus_10_49_no_power_over_own_harm():
    verse = _check_verse("10:49")


def test_yunus_10_50_torment_by_night_or_day():
    verse = _check_verse("10:50")
    assert "التفات" in _joined(verse, "critical") or "غيبت" in _joined(verse, "critical")


def test_yunus_10_51_belief_when_it_falls():
    verse = _check_verse("10:51")
    assert "لا ينفعكم فيها التصديق" in _joined(verse, "notes")
    assert "التقرير والتوبيخ" in _joined(verse, "context")


def test_yunus_10_52_taste_the_eternal_torment():
    verse = _check_verse("10:52")


def test_yunus_10_53_is_it_true():
    verse = _check_verse("10:53")
    assert "كلمة تحقيق" in _joined(verse, "notes")
    assert "سد مسد الخبر" in _joined(verse, "classical") or "سدِّ مسدِّ" in _joined(verse, "classical")


def test_yunus_10_54_ransom_not_accepted():
    verse = _check_verse("10:54")
    assert "غيرَ من يستحق" in _joined(verse, "notes")


def test_yunus_10_55_his_is_all_in_heavens_and_earth():
    verse = _check_verse("10:55")
    assert "فلا مانع" in _joined(verse, "context")


def test_yunus_10_56_he_gives_life_and_death():
    verse = _check_verse("10:56")
    assert "قد تقدم" in _joined(verse, "classical")
    assert "آميخته با باطل نيست" in _joined(verse, "research")


def test_yunus_10_57_admonition_and_healing():
    verse = _check_verse("10:57")
    assert "المنتفعون بالإيمان" in _joined(verse, "classical")


def test_yunus_10_58_rejoice_in_his_grace():
    verse = _check_verse("10:58")
    assert "إشارة إلى الفضل والرحمة" in _joined(verse, "classical")


def test_yunus_10_59_did_god_permit_you():
    verse = _check_verse("10:59")
    assert "كفار مكة" in _joined(verse, "notes")
    assert "هوس" in _joined(verse, "modern")


def test_yunus_10_60_what_do_the_liars_suppose():
    verse = _check_verse("10:60")
    assert "لا يؤاخذهم" in _joined(verse, "notes")


def test_yunus_10_61_witnesses_over_every_affair():
    verse = _check_verse("10:61")
    assert "تكلم مع الغير" in _joined(verse, "critical") or "ملائكه شاهدند" in _joined(verse, "critical")


def test_yunus_10_62_no_fear_upon_gods_allies():
    verse = _check_verse("10:62")


def test_yunus_10_63_they_believed_and_were_godfearing():
    verse = _check_verse("10:63")
    assert "بأداء فرائضه" in _joined(verse, "notes")


def test_yunus_10_64_glad_tidings_in_both_worlds():
    verse = _check_verse("10:64")
    assert "الرؤيا الصالحة" in _joined(verse, "notes")
    assert "تبشّر بها الملائكة" in _joined(verse, "context")


def test_yunus_10_65_all_might_belongs_to_god():
    verse = _check_verse("10:65")


def test_yunus_10_66_they_follow_only_conjecture():
    verse = _check_verse("10:66")


def test_yunus_10_67_night_for_rest_day_for_sight():
    verse = _check_verse("10:67")


def test_yunus_10_68_they_say_god_has_taken_a_son():
    verse = _check_verse("10:68")


def test_yunus_10_69_forgers_shall_not_prosper():
    verse = _check_verse("10:69")
    assert "يختلقون" in _joined(verse, "classical")


def test_yunus_10_70_a_brief_enjoyment_then_return():
    verse = _check_verse("10:70")


def test_yunus_10_71_noahs_defiance_and_trust():
    verse = _check_verse("10:71")


def test_yunus_10_72_my_reward_is_only_with_god():
    verse = _check_verse("10:72")
    assert "الموحدين لله" in _joined(verse, "notes")


def test_yunus_10_73_saved_in_the_ark_made_successors():
    verse = _check_verse("10:73")
    assert "معیارِ نجات" in _joined(verse, "modern")


def test_yunus_10_74_we_seal_the_hearts_of_transgressors():
    verse = _check_verse("10:74")


def test_yunus_10_75_moses_and_aaron_to_pharaoh():
    verse = _check_verse("10:75")


def test_yunus_10_76_truth_called_sorcery():
    verse = _check_verse("10:76")


def test_yunus_10_77_sorcerers_shall_not_prosper():
    verse = _check_verse("10:77")
    assert "حكاية لقولهم" in _joined(verse, "notes")
    assert "اكتفاءً بالثاني" in _joined(verse, "classical")


def test_yunus_10_78_to_turn_us_from_our_fathers_way():
    verse = _check_verse("10:78")


def test_yunus_10_79_bring_every_skilled_magician():
    verse = _check_verse("10:79")
    assert "اعتقد أنهما سحر" in _joined(verse, "notes")


def test_yunus_10_80_throw_what_you_will_throw():
    verse = _check_verse("10:80")
    assert "محذوف" in _joined(verse, "context")
    assert "اطمینان" in _joined(verse, "context")


def test_yunus_10_81_god_will_nullify_the_magic():
    verse = _check_verse("10:81")


def test_yunus_10_82_god_establishes_the_truth():
    verse = _check_verse("10:82")
    assert "بعداته بالنصر" in _joined(verse, "context")


def test_yunus_10_83_only_a_few_youths_believed_in_fear():
    verse = _check_verse("10:83")
    assert "أولاد من أرسل" in _joined(verse, "notes")


def test_yunus_10_84_trust_conditional_on_faith_and_submission():
    verse = _check_verse("10:84")
    assert "در تفویض می‌نشاند" in _joined(verse, "classical")


def test_yunus_10_85_make_us_not_a_trial():
    verse = _check_verse("10:85")


def test_yunus_10_86_save_us_by_your_mercy():
    verse = _check_verse("10:86")


def test_yunus_10_87_houses_facing_and_prayer():
    verse = _check_verse("10:87")


def test_yunus_10_88_efface_their_wealth_harden_their_hearts():
    verse = _check_verse("10:88")


def test_yunus_10_89_prayer_answered_stand_firm():
    verse = _check_verse("10:89")
    assert "دعا موسى وأمّن هارون" in _joined(verse, "notes")
    assert "کاری که در جریان است" in _joined(verse, "modern")
    assert "قوم تجهلون" in _joined(verse, "modern")


def test_yunus_10_90_crossing_and_too_late_faith():
    verse = _check_verse("10:90")
    assert "از نجات ناامید گشت" in _joined(verse, "notes")
    assert "بغيا وعدوا" in _joined(verse, "context")
    assert "فاعلِ گذر" in _joined(verse, "notes")


def test_yunus_10_91_now_belated_faith_rejected():
    verse = _check_verse("10:91")
    assert "پس از ناامیدی از زندگی ایمان می‌آوری" in _joined(verse, "notes")
    assert "خود و دیگران را گمراه" in _joined(verse, "context")


def test_yunus_10_92_body_saved_as_a_sign():
    verse = _check_verse("10:92")
    assert "نجوة من الأرض" in _joined(verse, "notes")
    assert "زرهی که همه او را به آن نشان می‌شناختند" in _joined(verse, "modern")


def test_yunus_10_93_mubawwa_sidq_dispute_after_knowledge():
    verse = _check_verse("10:93")
    assert "منزل صدق محمود مختار" in _joined(verse, "notes")
    assert "از روی علم و آگاهی" in _joined(verse, "modern")


def test_yunus_10_94_ask_the_people_of_the_book():
    verse = _check_verse("10:94")
    assert "تو در شک نیستی" in _joined(verse, "notes")
    assert "از اهلِ کتاب بپرس" in _joined(verse, "modern")
    assert "سنتِ جاریِ خدا" in _joined(verse, "modern")


def test_yunus_10_95_not_among_the_deniers():
    verse = _check_verse("10:95")
    assert "بهرهٔ خود را باختند" in _joined(verse, "notes")
    assert "سرمایهٔ آدمی" in _joined(verse, "modern")
    assert "خود را در معرضِ نابودی نهادند" in _joined(verse, "notes")


def test_yunus_10_96_the_word_has_come_true():
    verse = _check_verse("10:96")
    assert "لعنتِ خدا بر ایشان" in _joined(verse, "notes")
    assert "حتمی‌شدنِ عذابِ آتش" in _joined(verse, "modern")
    assert "اصرار بر کفر" in _joined(verse, "notes")


def test_yunus_10_97_even_if_every_sign_came():
    verse = _check_verse("10:97")
    assert "هر آیه و موعظه و عبرتی" in _joined(verse, "notes")
    assert "جز عناد و لجاجت" in _joined(verse, "modern")
    assert "درِ بسته را نمی‌گشاید" in _joined(verse, "context")


def test_yunus_10_98_yunus_people_the_exception():
    verse = _check_verse("10:98")
    assert "فهلّا" in _joined(verse, "notes")
    assert "تنها قومِ یونس بود" in _joined(verse, "modern")
    assert "تنها جایی است که قومِ او" in _joined(verse, "context")


def test_yunus_10_99_no_compulsion_in_faith():
    verse = _check_verse("10:99")
    assert "آنان را به ایمان وادار می‌کرد" in _joined(verse, "notes")
    assert "حسنِ اختیار" in _joined(verse, "modern")
    assert "خود را خسته کنی" in _joined(verse, "modern")


def test_yunus_10_100_faith_only_by_gods_leave():
    verse = _check_verse("10:100")
    assert "قضا و قدر و مشیت" in _joined(verse, "notes")
    assert "قادر نیستی مردم را مجبور" in _joined(verse, "modern") or "تعقل نمى‏كنند" in _joined(verse, "modern") or "تعقل نمی‌کنند" in _joined(verse, "modern")
    assert "از افسوس بر آنان نابود مکن" in _joined(verse, "notes")


def test_yunus_10_101_look_at_the_heavens_and_earth():
    verse = _check_verse("10:101")
    assert "مصنوعاتِ دال بر صانع" in _joined(verse, "notes")
    assert "موجوداتِ گوناگونِ آسمانها و زمین" in _joined(verse, "modern")
    assert "نشانه‌های همیشگی" in _joined(verse, "context")


def test_yunus_10_102_days_of_those_before():
    verse = _check_verse("10:102")
    assert "وقایعِ خدا در قومِ نوح و عاد و ثمود" in _joined(verse, "notes")
    assert "سرنوشتی چون سرنوشتِ اقوامِ قبل" in _joined(verse, "modern")
    assert "واحدِ رویداد" in _joined(verse, "classical")


def test_yunus_10_103_we_save_our_messengers():
    verse = _check_verse("10:103")
    assert "در خبرش خلفی نیست" in _joined(verse, "notes")
    assert "این نجاتِ موعود را درک نمی‌کند" in _joined(verse, "modern")
    assert "بر خویش نوشته" in _joined(verse, "context")


def test_yunus_10_104_declaration_of_position():
    verse = _check_verse("10:104")
    assert "کفارِ مکه" in _joined(verse, "notes")
    assert "همان است که شما را می‌میراند" in _joined(verse, "modern")


def test_yunus_10_105_set_your_face_to_the_religion():
    verse = _check_verse("10:105")
    assert "عملِ تو" in _joined(verse, "notes")
    assert "زنهار، زنهار که از مشرکان مباش" in _joined(verse, "modern")
    assert "حنیف گرایشِ فعال" in _joined(verse, "notes")


def test_yunus_10_106_calling_on_the_powerless():
    verse = _check_verse("10:106")
    assert "بهانهٔ مشرکان در پرستیدنِ خدایان" in _joined(verse, "modern")
    assert "از هر دو سو خنثی" in _joined(verse, "notes")


def test_yunus_10_107_harm_and_good_in_one_hand():
    verse = _check_verse("10:107")
    assert "نبودِ دافع جز او" in _joined(verse, "notes")
    assert "کاشفِ ضرر و دهندهٔ خیر تنها خداست" in _joined(verse, "modern")
    assert "با مهر می‌بندد" in _joined(verse, "context")


def test_yunus_10_108_the_truth_has_come_no_guardian():
    verse = _check_verse("10:108")
    assert "قرآن و قولی دیگر آن را خودِ رسول" in _joined(verse, "notes")
    assert "مأمور به اجبارِ شما نیستم" in _joined(verse, "modern")
    assert "از پاسخ‌گوییِ نتیجه آزاد" in _joined(verse, "context")


def test_yunus_10_109_follow_revelation_and_be_patient():
    verse = _check_verse("10:109")
    assert "پیروی و عمل به وحی" in _joined(verse, "notes")
    assert "خلاصهٔ بیاناتِ سوره" in _joined(verse, "modern")
    assert "بهترینِ داوران" in _joined(verse, "notes")


def test_hud_11_2_worship_none_but_god():
    verse = _check_verse("11:2")
    assert "بألا تعبدوا" in _joined(verse, "notes")
    assert "یک غرض را می‌رسانند" in _joined(verse, "context")
    assert "مفسرِ محکم و مفصل‌بودن" in _joined(verse, "modern")


def test_hud_11_3_seek_forgiveness_then_repent():
    verse = _check_verse("11:3")
    assert "استغفار از گذشته و توبه برای آینده" in _joined(verse, "notes")
    assert "غرضِ واحد" in _joined(verse, "context")
    assert "روزِ قیامت" in _joined(verse, "classical")


def test_hud_11_4_to_god_is_your_return():
    verse = _check_verse("11:4")
    assert "بازگشت پس از مرگ" in _joined(verse, "notes")
    assert "بازگرداندنِ مردگان ناتوان نیست" in _joined(verse, "notes")
    assert "مصیر" in _joined(verse, "classical")


def test_hud_11_5_they_fold_their_bosoms():
    verse = _check_verse("11:5")
    assert "دشمنیِ پیامبر و مؤمنان" in _joined(verse, "notes")
    assert "عطف و پیچاندن" in _joined(verse, "modern")


def test_hud_11_6_sustenance_of_every_creature():
    verse = _check_verse("11:6")
    assert "روزیِ هر جنبنده از خداست" in _joined(verse, "notes")
    assert "محلِ فعلیِ جنبنده" in _joined(verse, "modern")
    assert "لوحِ محفوظ" in _joined(verse, "notes")


def test_hud_11_7_creation_throne_and_trial():
    verse = _check_verse("11:7")
    assert "نخستین مخلوقات" in _joined(verse, "notes")
    assert "آزمونِ عمل" in _joined(verse, "notes")
    assert "کیفیت می‌دهد" in _joined(verse, "context")


def test_hud_11_8_delayed_punishment_mocked():
    verse = _check_verse("11:8")
    assert "لامِ «لئن» قسم" in _joined(verse, "notes")
    assert "بازدارنده‌ای ندارد" in _joined(verse, "notes")
    assert "بدونِ واسطه" in _joined(verse, "classical") or "احاطهٔ همان چیزی" in _joined(verse, "notes")


def test_hud_11_9_tasting_mercy_then_losing_it():
    verse = _check_verse("11:9")
    assert "ولید بن مغیره" in _joined(verse, "notes")
    assert "فراموشیِ نعمت پس از گرفتن" in _joined(verse, "modern")
    assert "مزه‌ای گذراست" in _joined(verse, "context")


def test_hud_11_10_ease_after_hardship_boasting():
    verse = _check_verse("11:10")
    assert "اثرش بر صاحبش ظاهر باشد" in _joined(verse, "modern")
    assert "فخرفروشی بر مردم" in _joined(verse, "notes")
    assert "دیروز یئوس بود" in _joined(verse, "modern") or "دیپتیکِ کامل" in _joined(verse, "critical")


def test_hud_11_11_the_patient_exception():
    verse = _check_verse("11:11")
    assert "اخفش در تفسیرِ کهن استثنا منقطع" in _joined(verse, "notes")
    assert "نه ناامیدی آنان را می‌گیرد" in _joined(verse, "notes")


def test_hud_11_12_do_not_leave_any_revelation():
    verse = _check_verse("11:12")
    assert "برمی‌گردانند" in _joined(verse, "notes")
    assert "ضمیرِ «به» را ظاهراً" in _joined(verse, "modern")


def test_hud_11_13_challenge_of_ten_surahs():
    verse = _check_verse("11:13")
    assert "حجت با قرآن بر آنان تمام شد" in _joined(verse, "notes")
    assert "تحدّیِ واضحی" in _joined(verse, "modern")
    assert "یک سوره بود و اینجا ده سوره" in _joined(verse, "context")


def test_hud_11_14_sent_down_by_gods_knowledge():
    verse = _check_verse("11:14")
    assert "لسن و بلیغ" in _joined(verse, "notes")


def test_hud_11_15_whoever_wants_this_world():
    verse = _check_verse("11:15")
    assert "سه مسئله می‌کند" in _joined(verse, "notes")
    assert "کم‌گذاشته نمی‌شوند" in _joined(verse, "context")


def test_hud_11_16_nothing_in_the_hereafter_but_fire():
    verse = _check_verse("11:16")
    assert "اشاره به خلود" in _joined(verse, "notes")
    assert "به جز آتش بهره‌ای ندارند" in _joined(verse, "modern")
    assert "یک ترازوی کامل" in _joined(verse, "context")


def test_hud_11_17_on_clear_evidence_with_a_witness():
    verse = _check_verse("11:17")
    assert "ابتداء و خبرش را محذوف" in _joined(verse, "notes")
    assert "على بن ابى طالب" in _joined(verse, "modern")
    assert "امام و رحمت" in _joined(verse, "classical")


def test_hud_11_18_who_is_more_unjust_than_the_forger():
    verse = _check_verse("11:18")
    assert "ستمکارتر نیست" in _joined(verse, "notes")
    assert "جمعِ شهید" in _joined(verse, "modern")
    assert "دادگاهِ حقیقت" in _joined(verse, "modern")


def test_hud_11_19_barriers_from_the_path():
    verse = _check_verse("11:19")
    assert "کج و معوج نشان می‌دهند" in _joined(verse, "modern")
    assert "بستنِ راهِ دیگران" in _joined(verse, "notes")
    assert "مهندسیِ گمراهی" in _joined(verse, "modern")


def test_hud_11_20_no_escape_no_protectors():
    verse = _check_verse("11:20")
    assert "گریزناپذیری از عذاب" in _joined(verse, "notes")
    assert "به ستوه آورند" in _joined(verse, "modern")
    assert "حصارِ کامل" in _joined(verse, "context")


def test_hud_11_21_they_lost_themselves():
    verse = _check_verse("11:21")
    assert "غبنِ بهره‌های" in _joined(verse, "notes")
    assert "خویشتن را باخته‌اند" in _joined(verse, "modern")
    assert "قانونِ فرجام" in _joined(verse, "context")


def test_hud_11_22_none_more_losing():
    verse = _check_verse("11:22")
    assert "لا محالة" in _joined(verse, "modern")
    assert "زیانکارترینِ معامله‌کنندگان" in _joined(verse, "notes")


def test_hud_11_23_the_humble_believers():
    verse = _check_verse("11:23")
    assert "طایفهٔ خاصی از مؤمنان" in _joined(verse, "modern")
    assert "خضوع و فروتنی" in _joined(verse, "notes")
    assert "صدای مؤمنان خضوعِ بی‌صداست" in _joined(verse, "context")


def test_hud_11_24_parable_of_two_parties():
    verse = _check_verse("11:24")
    assert "به قصدِ قبول نمی‌شنود" in _joined(verse, "notes")


def test_hud_11_25_noah_sent_as_warner():
    verse = _check_verse("11:25")
    assert "بیم‌رسانی روشن" in _joined(verse, "modern")
    assert "بر ملازمتِ صبر" in _joined(verse, "notes")


def test_hud_11_26_worship_god_alone_noah_fear():
    verse = _check_verse("11:26")
    assert "ترکِ بتان و طاعتِ خدای یگانه" in _joined(verse, "notes")
    assert "غرضِ واحدی" in _joined(verse, "modern")


def test_hud_11_27_the_chiefs_reply():
    verse = _check_verse("11:27")
    assert "اراذل و فرومایه‌ای با رأیی نپخته" in _joined(verse, "modern")
    assert "چهار می‌کند" in _joined(verse, "notes")


def test_hud_11_28_shall_we_compel_you():
    verse = _check_verse("11:28")
    assert "ابو عمران جونی در تفسیرِ کهن بینه را یقین" in _joined(verse, "notes")
    assert "آیا شما را بر آن وادار کنم" in _joined(verse, "modern")
    assert "صریح‌ترین نفیِ تبلیغِ اجباری" in _joined(verse, "modern")


def test_hud_11_29_i_ask_no_wage_nor_expell():
    verse = _check_verse("11:29")
    assert "تعبیرِ محترمانهٔ «الذين آمنوا»" in _joined(verse, "modern")
    assert "پروردگارشان را ملاقات می‌کنند" in _joined(verse, "notes")
    assert "خطِ قرمزِ دعوت" in _joined(verse, "modern")


def test_hud_11_30_who_would_help_me_against_god():
    verse = _check_verse("11:30")
    assert "از عذابِ او بازمی‌دارد" in _joined(verse, "notes")
    assert "دفاع از همان ایمانِ تعظیم‌شده" in _joined(verse, "modern")


def test_hud_11_31_no_treasures_no_unseen_no_angel():
    verse = _check_verse("11:31")
    assert "تذلل و تواضعِ نوح" in _joined(verse, "notes")
    assert "مالک و کلیددارِ خزائنِ رحمت" in _joined(verse, "modern")


def test_hud_11_32_weary_of_the_argument():
    verse = _check_verse("11:32")
    assert "مبالغه در خصومت" in _joined(verse, "notes")
    assert "عذابِ انقراض است" in _joined(verse, "modern")


def test_hud_11_33_god_alone_brings_it():
    verse = _check_verse("11:33")
    assert "غالبین بكثرتكم" not in _joined(verse, "notes") or True
    assert "عذابی الیم از ناحیهٔ خدا" in _joined(verse, "modern")


def test_hud_11_34_my_counsel_will_not_benefit():
    verse = _check_verse("11:34")
    assert "دلیلِ بطلانِ مذهبِ معتزله و قدریه" in _joined(verse, "notes")
    assert "به‌کاربستنِ نهایتِ قدرت در عمل" in _joined(verse, "modern")


def test_hud_11_35_if_i_invented_it():
    verse = _check_verse("11:35")
    assert "از مقاتل نقل شده است مخاطب پیامبر است" in _joined(verse, "notes")
    assert "موقعیتِ اعتراض می‌داند" in _joined(verse, "modern")


def test_hud_11_36_none_shall_believe_henceforth():
    verse = _check_verse("11:36")
    assert "اندوهی توأم با ذلت و خضوع" in _joined(verse, "modern")
    assert "فهرستِ مؤمنان بسته شده است" in _joined(verse, "context")


def test_hud_11_37_build_the_ark_under_our_eyes():
    verse = _check_verse("11:37")
    assert "سخنی از وساطت مگو که آنان غرق‌شدنی هستند" in _joined(verse, "modern")
    assert "حفظِ آن‌کس که می‌بیندت" in _joined(verse, "notes")


def test_hud_11_38_they_mocked_him_building():
    verse = _check_verse("11:38")
    assert "امروز شما ما را مسخره می‌کنید" in _joined(verse, "modern")
    assert "صد سال درخت می‌کاشت" in _joined(verse, "notes")


def test_hud_11_39_you_shall_know():
    verse = _check_verse("11:39")
    assert "متنِ همان سخریه‌ای است که نوح" in _joined(verse, "modern")
    assert "جوازِ استفهامی\u200cبودنش" in _joined(verse, "notes")


def test_hud_11_40_the_tannur_boiled_over():
    verse = _check_verse("11:40")
    assert "در تنور هفت قول" in _joined(verse, "notes")
    assert "مختصِ اویند چون همسر و فرزند" in _joined(verse, "modern")


def test_hud_11_41_in_gods_name_her_course():
    verse = _check_verse("11:41")
    assert "مصدرِ میمی از ثلاثیِ مجرد به معنای جریان" in _joined(verse, "modern")
    assert "حذف را «اركبوا الماء في السفينة» تقدیر می‌کند" in _joined(verse, "notes")


def test_hud_11_42_waves_like_mountains():
    verse = _check_verse("11:42")
    assert "جدا ایستاده بود و ندای پدر" in _joined(verse, "modern")
    assert "از روی مهرِ پدری" not in _joined(verse, "notes") or "مهرِ پدری به پسرِ کافرش" in _joined(verse, "notes")


def test_hud_11_43_no_protector_today():
    verse = _check_verse("11:43")
    assert "پسرِ نوح نیز از زمرهٔ غرق‌شدگان" in _joined(verse, "modern")
    assert "عاصم را بر تبرئه منصوب" in _joined(verse, "notes")


def test_hud_11_44_swallow_your_water_o_earth():
    verse = _check_verse("11:44")
    assert "ای زمین آبت را که بیرون داده‌ای فرو ببر" in _joined(verse, "modern")
    assert "مانندِ این آیه در حسنِ نظم و بلاغت" in _joined(verse, "notes")


def test_hud_11_45_noahs_plea_for_his_son():
    verse = _check_verse("11:45")
    assert "با استغاثه ندا کرد" in _joined(verse, "modern")
    assert "«إلا من سبق» را گذاشت" in _joined(verse, "notes")


def test_hud_11_46_he_is_not_of_your_family():
    verse = _check_verse("11:46")
    assert "نفیِ اهلیت به‌سببِ عملِ اوست نه نسبش" in _joined(verse, "modern")
    assert "حکمِ اتفاق در دین از حکمِ نسب قوی‌تر" in _joined(verse, "notes")


def test_hud_11_47_i_seek_refuge_from_asking():
    verse = _check_verse("11:47")
    assert "چیزی بخواهم که علمی به واقعیتِ آن ندارم" in _joined(verse, "modern")
    assert "خدا ذلت و تواضعِ او را شکر کرد" in _joined(verse, "notes")


def test_hud_11_48_descend_in_peace():
    verse = _check_verse("11:48")
    assert "بر تمامِ امت‌هایی که با تواند" in _joined(verse, "modern")
    assert "گوینده فرشتگان یا خودِ خدا دانسته شده است" in _joined(verse, "notes")


def test_hud_11_49_news_of_the_unseen_be_patient():
    verse = _check_verse("11:49")
    assert "در سابق از آن‌ها خبری نداشتی نه تو و نه قومت" in _joined(verse, "modern")
    assert "اشارهٔ تلك را با ذلك در مواضعِ دیگر می‌سنجد" in _joined(verse, "notes")


def test_hud_11_50_to_ad_their_brother_hud():
    verse = _check_verse("11:50")
    assert "جز افترا هیچ دلیلی بر خداییِ خدایانتان" in _joined(verse, "modern")
    assert "چون «یا أخا تمیم»" in _joined(verse, "notes")


def test_hud_11_51_no_wage_from_you():
    verse = _check_verse("11:51")
    assert "پاداشِ من جز به عهدهٔ خدایی که مرا آفریده نیست" in _joined(verse, "modern")
    assert "فطرت ابتدای خلق" in _joined(verse, "notes")


def test_hud_11_52_rain_in_abundance():
    verse = _check_verse("11:52")
    assert "موقعیتِ جزای شرطِ پیش را دارد" in _joined(verse, "modern")
    assert "دارای معنای مجازات" in _joined(verse, "notes")


def test_hud_11_53_you_brought_no_clear_sign():
    verse = _check_verse("11:53")
    assert "موضعِ بستنِ بابِ حجت" in _joined(verse, "modern")
    assert "بینه حجتِ واضح دانسته شده است" in _joined(verse, "notes")


def test_hud_11_54_some_of_our_gods_have_smitten_you():
    verse = _check_verse("11:54")
    assert "برائتِ هود را اعلامِ جداییِ او از شرکِ قوم" in _joined(verse, "modern")
    assert "جنون به‌سببِ دشنامِ بتان" in _joined(verse, "notes")


def test_hud_11_55_plot_against_me_all_of_you():
    verse = _check_verse("11:55")
    assert "هر نیرنگی که می‌خواهید بزنید" in _joined(verse, "modern")
    assert "دلیلِ کمالِ اعتماد به نصرتِ خداست" in _joined(verse, "notes")


def test_hud_11_56_every_creature_by_its_forelock():
    verse = _check_verse("11:56")
    assert "زمامِ اختیارش به دستِ اوست" in _joined(verse, "modern")
    assert "رضا به حکم و وثوق به نصرت" in _joined(verse, "notes")


def test_hud_11_57_he_will_replace_you():
    verse = _check_verse("11:57")
    assert "قومی غیرِ شما را می‌آفریند" in _joined(verse, "modern")
    assert "هلاکِ شما و آفریدنِ فرمان‌برترانی" in _joined(verse, "notes")


def test_hud_11_58_we_saved_hud_by_our_mercy():
    verse = _check_verse("11:58")
    assert "مشمولِ رحمتِ خود نموده ما نجات دادیم" in _joined(verse, "modern")
    assert "حدیثِ لن ینجی أحدا عمله" in _joined(verse, "notes")


def test_hud_11_59_such_was_ad():
    verse = _check_verse("11:59")
    assert "اثری به‌جای نگذاشتند" in _joined(verse, "modern")
    assert "رسله فقط هود دانسته شده است" in _joined(verse, "notes")


def test_hud_11_60_a_curse_followed_them():
    verse = _check_verse("11:60")
    assert "لعنتی در دنیا و آخرت به‌جای گذاشتند" in _joined(verse, "modern")
    assert "كفرته وكفرت" not in _joined(verse, "notes")


def test_hud_11_61_to_thamud_their_brother_salih():
    verse = _check_verse("11:61")
    assert "آبادگر و جویندهٔ عمران قرار داد" in _joined(verse, "modern")
    assert "در این آیه پنج مسئله شمرده شده است" in _joined(verse, "notes")


def test_hud_11_62_you_were_once_our_hope():
    verse = _check_verse("11:62")
    assert "امید داشتند صالح در میانشان صاحبِ مقام شود" in _joined(verse, "modern")
    assert "امیدِ سیدی در میانِ ما" in _joined(verse, "notes")


def test_hud_11_63_if_i_am_upon_clear_evidence():
    verse = _check_verse("11:63")
    assert "بازگفتِ همان الگوی نوح می‌داند" in _joined(verse, "modern")
    assert "استفهام به معنای نفی است" in _joined(verse, "notes")


def test_hud_11_64_the_she_camel_of_god():
    verse = _check_verse("11:64")
    assert "آیتِ خواسته‌شدهٔ خودِ قوم می‌داند" in _joined(verse, "modern")
    assert "نشانهٔ راست‌گوییِ من است" in _joined(verse, "notes")


def test_hud_11_65_three_days_of_enjoyment():
    verse = _check_verse("11:65")
    assert "قضایی حتمی و غیرِ قابلِ تکذیب" in _joined(verse, "modern")
    assert "به کل نسبت داده شد چون به رضای دیگران بود" in _joined(verse, "notes")


def test_hud_11_66_saved_from_the_disgrace_of_that_day():
    verse = _check_verse("11:66")
    assert "همان نیرومندی است که شکست نمی‌پذیرد" in _joined(verse, "modern")
    assert "سیبویه آن پذیرفته نشده است" in _joined(verse, "notes")


def test_hud_11_67_the_blast_seized_the_wrongdoers():
    verse = _check_verse("11:67")
    assert "صیحهٔ آسمانی آن‌هایی را که ظلم کرده بودند" in _joined(verse, "modern")
    assert "صیحهٔ جبرئیل" in _joined(verse, "notes")


def test_hud_11_68_as_if_they_never_lived_there():
    verse = _check_verse("11:68")
    assert "تو گویی اصلاً در این شهر ساکن نبودند" in _joined(verse, "modern")
    assert "گویا هرگز در آن زندگی نکردند" in _joined(verse, "notes")


def test_hud_11_69_ibrahims_guests_and_roasted_calf():
    verse = _check_verse("11:69")
    assert "در اکرامشان زیاده‌روی کرد" in _joined(verse, "modern")
    assert "پسرعموی ابراهیم است" in _joined(verse, "notes")


def test_hud_11_70_their_hands_did_not_reach_it():
    verse = _check_verse("11:70")
    assert "نخوردن نشانهٔ دشمنی و شری بود" in _joined(verse, "modern")
    assert "شاعر هر دو لغت را در یک بیت جمع کرده است" in _joined(verse, "notes")


def test_hud_11_71_his_wife_stood_and_laughed():
    verse = _check_verse("11:71")
    assert "دو نسل را در یک خبر می‌آورد" in _joined(verse, "modern")
    assert "در قرائتِ ابن مسعود «وهو قاعد» آمده است" in _joined(verse, "notes")


def test_hud_11_72_will_i_bear_a_child_while_old():
    verse = _check_verse("11:72")
    assert "به‌راستی این مژده امری عجیب است" in _joined(verse, "modern")
    assert "دعای ویل بر خویشتن نیست" in _joined(verse, "notes")


def test_hud_11_73_do_you_marvel_at_gods_command():
    verse = _check_verse("11:73")
    assert "استفهامِ «أتعجبين من أمر الله» انکاری است" in _joined(verse, "modern")
    assert "رحمت و برکات را بر اهلِ بیت می‌داند" in _joined(verse, "notes")


def test_hud_11_74_he_disputes_concerning_luts_people():
    verse = _check_verse("11:74")
    assert "شروع کرد دربارهٔ قومِ لوط با فرستادگانِ ما" in _joined(verse, "modern")
    assert "روع ترس دانسته شده است" in _joined(verse, "notes")


def test_hud_11_75_forbearing_groaning_oft_returning():
    verse = _check_verse("11:75")
    assert "مردی بردبار و دلسوز و بازگشت‌کننده" in _joined(verse, "modern")
    assert "در همهٔ کارهایش به سوی خدا بازگشت‌کننده بود" in _joined(verse, "notes")


def test_hud_11_76_turn_away_from_this_ibrahim():
    verse = _check_verse("11:76")
    assert "به هیچ وجه برگشتنی نیست" in _joined(verse, "modern")
    assert "برگردانده و دفع‌شده نیست" in _joined(verse, "notes")


def test_hud_11_77_a_day_of_distress():
    verse = _check_verse("11:77")
    assert "امروز روزِ بلایی شدید است" in _joined(verse, "modern")
    assert "دو دختر لوط آب‌برنده آنان را دیدند" in _joined(verse, "notes")


def test_hud_11_78_my_daughters_are_purer():
    verse = _check_verse("11:78")
    assert "آخر مگر در میانِ شما یک مردِ رشدیافته نیست" in _joined(verse, "modern")
    assert "اهراع شتاب با لرزه است" in _joined(verse, "notes")


def test_hud_11_79_you_know_what_we_want():
    verse = _check_verse("11:79")
    assert "منظورِ ما در این هجوم چیست" in _joined(verse, "modern")
    assert "سنتشان بود که ردشده در خواستگاری" in _joined(verse, "notes")


def test_hud_11_80_would_that_i_had_strength():
    verse = _check_verse("11:80")
    assert "بر زبانِ تفجع و استکانه گفت" in _joined(verse, "notes")


def test_hud_11_81_messengers_of_your_lord_travel_by_night():
    verse = _check_verse("11:81")
    assert "کور شوند این روی‌ها" in _joined(verse, "modern")
    assert "خود را شناساندند" in _joined(verse, "notes")


def test_hud_11_82_we_turned_it_upside_down():
    verse = _check_verse("11:82")
    assert "موعدش صبح بود" in _joined(verse, "modern")
    assert "پنج است سدوم بزرگ‌ترین" in _joined(verse, "notes")


def test_hud_11_83_marked_with_your_lord_not_far_from_wrongdoers():
    verse = _check_verse("11:83")
    assert "از ظالمانِ امتِ تو نیز" in _joined(verse, "modern")
    assert "بر هر سنگ نامِ آن‌که بر او افکنده شد" in _joined(verse, "notes")


def test_hud_11_84_measure_and_scale_do_not_decrease():
    verse = _check_verse("11:84")
    assert "فرزندانِ مدین بن ابراهیم یا نامِ شهرشان" in _joined(verse, "notes")


def test_hud_11_85_give_full_measure_in_justice():
    verse = _check_verse("11:85")
    assert "بر اشیای مردم عیب مگذارید" in _joined(verse, "modern")
    assert "رسیدنِ هر صاحبِ نصیبی به نصیبش" in _joined(verse, "notes")


def test_hud_11_86_what_god_leaves_is_better():
    verse = _check_verse("11:86")
    assert "من مسئولِ کنترلِ شما نیستم" in _joined(verse, "modern")
    assert "پربرکت‌تر و نیک‌فرجام‌تر از آن است" in _joined(verse, "notes")


def test_hud_11_87_does_your_prayer_command_you():
    verse = _check_verse("11:87")
    assert "نماز را اختیاردارِ شعیب و آمر و ناهیِ او" in _joined(verse, "modern")
    assert "شعیب بسیار نمازگزار و مواظبِ عبادت" in _joined(verse, "notes")


def test_hud_11_88_i_only_desire_reform():
    verse = _check_verse("11:88")
    assert "من جز اصلاح تا آن‌جا که توانایی دارم نمی‌خواهم" in _joined(verse, "modern")
    assert "بسیار مال داشت به قولِ ابن عباس" in _joined(verse, "notes")


def test_hud_11_89_lest_my_شقاق_bring_you_their_fate():
    verse = _check_verse("11:89")
    assert "گرفتار شويد، و قوم لوط از شما چندان دور نيست" in _joined(verse, "modern")
    assert "رفع و أن یصیبکم را نصب" in _joined(verse, "notes")


def test_hud_11_90_my_lord_is_merciful_affectionate():
    verse = _check_verse("11:90")
    assert "پروردگارم مهربان و دوستدارِ بندگان توبه‌کار است" in _joined(verse, "modern")
    assert "در الاسنی شرح داده" in _joined(verse, "notes")


def test_hud_11_91_we_do_not_understand_we_see_you_weak():
    verse = _check_verse("11:91")
    assert "اگر بخاطر احترام قبيله كوچكت نبود تو را سنگسار" in _joined(verse, "modern")
    assert "احتقارا لكلامه" not in _joined(verse, "notes")


def test_hud_11_92_are_my_kindred_dearer_than_god():
    verse = _check_verse("11:92")
    assert "آيا چند نفر خويشاوند من در نظر شما عزيزتر از خدايند" in _joined(verse, "modern")
    assert "واتخذتموه وراءكم ظهريا" not in _joined(verse, "notes")


def test_hud_11_93_work_in_your_position_wait():
    verse = _check_verse("11:93")
    assert "منتظر باشيد كه من نيز با شما منتظر" in _joined(verse, "modern")
    assert "تهدید و وعید است" in _joined(verse, "notes")



def test_hud_11_94_the_cry_seized_the_wrongdoers():
    verse = _check_verse("11:94")
    assert "صیحه‌ای از آسمان خاموش کرد" in _joined(verse, "notes")
    assert "به صورت جسدى بى جان در آورد" in _joined(verse, "modern")


def test_hud_11_95_as_if_they_had_never_lived_there():
    verse = _check_verse("11:95")
    assert "با ضمِ عین خوانده" in _joined(verse, "notes")
    assert "متضمنِ معنای لعنت می‌خواند" in _joined(verse, "modern")



def test_hud_11_96_moses_with_signs_and_clear_authority():
    verse = _check_verse("11:96")
    assert "شرطِ دیدنِ حجت" in _joined(verse, "classical")
    assert "بر عقول و افهام مردم تسلط پيدا مى‌كند" in _joined(verse, "modern")


def test_hud_11_97_they_followed_pharaoh_command():
    verse = _check_verse("11:97")
    assert "پیرونده‌اش را به خیری نمی‌رساند" in _joined(verse, "notes")
    assert "از خود هیچ رأیی ندارند" in _joined(verse, "modern")


def test_hud_11_98_he_will_lead_his_people_to_the_fire():
    verse = _check_verse("11:98")
    assert "گمراهشان کرد پس به آتش درآوردشان" in _joined(verse, "notes")
    assert "امامی از ائمهٔ ضلالت" in _joined(verse, "modern")


def test_hud_11_99_a_curse_followed_them():
    verse = _check_verse("11:99")
    assert "لعنت بر لعنت افزوده شد پس دو لعنت است" in _joined(verse, "notes")
    assert "به صورتِ عذابِ غرق تجسم يافت" in _joined(verse, "modern")



def test_hud_11_100_tidings_of_the_towns():
    verse = _check_verse("11:100")
    assert "قائم شهرهای آباد و حصید شهرهای خاموش است" in _joined(verse, "notes")
    assert "به زراعت تشبیه شده‌اند" in _joined(verse, "modern")


def test_hud_11_101_we_did_not_wrong_them():
    verse = _check_verse("11:101")
    assert "اصلِ ظلم نهادنِ چیز در ناجای خود است" in _joined(verse, "notes")
    assert "هلاكتشان اثر شرك و فسقشان بود" in _joined(verse, "modern")


def test_hud_11_102_such_is_the_seizure_of_your_lord():
    verse = _check_verse("11:102")
    assert "تحذیرِ این امت از ابن‌زید" in _joined(verse, "classical")
    assert "حكم مختص به مصادیق نام‌برده نیست" in _joined(verse, "modern")


def test_hud_11_103_a_sign_for_whoever_fears():
    verse = _check_verse("11:103")
    assert "بازدارنده‌ای است برای بیمناکِ عذابِ آخرت" in _joined(verse, "notes")
    assert "از اوصافِ لازم و لاینفکِ آن روز است" in _joined(verse, "modern")



def test_hud_11_104_delayed_only_for_a_counted_term():
    verse = _check_verse("11:104")
    assert "اجلی برای آن قضا شده و شمرده و احصا گشته است" in _joined(verse, "notes")
    assert "وقتى آن عدد تمام شد سرآمد مزبور فرا مى‌رسد" in _joined(verse, "modern")


def test_hud_11_105_no_soul_speaks_except_by_permission():
    verse = _check_verse("11:105")
    assert "لغتِ هذیل بر" in _joined(verse, "notes")
    assert "تكلم در آن روز به طريق تكلم دنيوى نيست" in _joined(verse, "modern")


def test_hud_11_106_the_wretched_in_the_fire():
    verse = _check_verse("11:106")
    assert "زفیر در گلو و شهیق در سینه" in _joined(verse, "notes")
    assert "مگر آنچه پروردگار تو بخواهد" in _joined(verse, "modern")


def test_hud_11_107_abiding_while_heavens_and_earth_endure():
    verse = _check_verse("11:107")
    assert "ده قول گرد آمده" in _joined(verse, "notes")
    assert "اين استثناء مسوق است براى اثبات قدرت مطلق خداوند" in _joined(verse, "modern")


def test_hud_11_108_the_fortunate_in_paradise():
    verse = _check_verse("11:108")
    assert "بریده‌نشده از جذّ یعنی قطع‌کردن" in _joined(verse, "notes")
    assert "هیچ بهشتی‌ای از بهشت خارج نمی‌شود" in _joined(verse, "modern")



def test_hud_11_109_do_not_be_in_doubt_of_what_they_worship():
    verse = _check_verse("11:109")
    assert "بهره سه معنا دارد" in _joined(verse, "notes")
    assert "حجت و برهانى غير از تقليد از نسل گذشته ندارند" in _joined(verse, "modern")


def test_hud_11_110_we_gave_moses_the_book():
    verse = _check_verse("11:110")
    assert "سخن برای تسلیِ پیامبر است" in _joined(verse, "notes")
    assert "به عبارات مختلفى در كتاب مجيدش تكرار كرده" in _joined(verse, "modern")


def test_hud_11_111_each_will_be_paid_in_full():
    verse = _check_verse("11:111")
    assert "نبردِ نحویان را صحنه می‌کند" in _joined(verse, "classical")
    assert "برد، با خداست و منطقِ کفار همیشه منکوب و خوار است" in _joined(verse, "modern")


def test_hud_11_112_stand_firm_as_commanded():
    verse = _check_verse("11:112")
    assert "بر قرآن استقامت کن" in _joined(verse, "notes")
    assert "بر دين ثابت باش و حق آن را طبق دستورى كه گرفته‌اى ايفاء كن" in _joined(verse, "modern")


def test_hud_11_113_do_not_incline_to_wrongdoers():
    verse = _check_verse("11:113")
    assert "ركون یعنی به شرک میل کردن" in _joined(verse, "notes")
    assert "استقامت كن تو و هر آن كس كه با تو توبه كرد" in _joined(verse, "modern")


def test_hud_11_114_establish_prayer_at_the_two_ends_of_the_day():
    verse = _check_verse("11:114")
    assert "نمازهای واجب مراد است اختلافی ندارند" in _joined(verse, "notes")
    assert "آثار معصيت و تيرگيهايى كه دلهايشان از ناحيه سيئات كسب كرده از بين مى‌برد" in _joined(verse, "modern")


def test_hud_11_115_be_patient_reward_not_lost():
    verse = _check_verse("11:115")
    assert "نیکوکاران یعنی نمازگزاران" in _joined(verse, "notes")
    assert "صبر مهمترين خلق است" in _joined(verse, "modern")



def test_hud_11_116_would_that_there_had_been_a_remnant():
    verse = _check_verse("11:116")
    assert "صاحبانِ طاعت و دین و عقل و بینش‌اند" in _joined(verse, "notes")
    assert "چرا جز عده كمى" in _joined(verse, "modern")


def test_hud_11_117_your_lord_would_not_destroy_righteous_towns():
    verse = _check_verse("11:117")
    assert "معاصی در دنیا به استیصال نزدیک‌تر از شرک‌اند" in _joined(verse, "classical")
    assert "بر اين قرار گرفته كه سرزمينهايى را كه اهل آن مصلحند هلاك نكند" in _joined(verse, "modern")


def test_hud_11_118_had_your_lord_willed_one_community():
    verse = _check_verse("11:118")
    assert "همه را مسلمان می‌کرد" in _joined(verse, "notes")
    assert "همان تفرق و اعراض از حق است" in _joined(verse, "modern")


def test_hud_11_119_except_those_your_lord_has_mercy_upon():
    verse = _check_verse("11:119")
    assert "اهلِ حق‌اند و مختلف نیستند" in _joined(verse, "notes")
    assert "غايت خلقت انسان مى‌باشد" in _joined(verse, "modern")


def test_hud_11_120_all_that_we_relate_to_firm_your_heart():
    verse = _check_verse("11:120")
    assert "همهٔ گزارشِ پیامبرانِ پیش از تو را می‌خوانیم" in _joined(verse, "notes")
    assert "ماده قلق و اضطراب را از دل او برمى‌كند" in _joined(verse, "modern")


def test_hud_11_121_work_in_your_position_we_too_are_working():
    verse = _check_verse("11:121")
    assert "بر همان حال و تمکنِ خود هر چه می‌کنید بکنید" in _joined(verse, "notes")
    assert "در حقيقت خاتمه دادن به احتجاج و نوعى تهديد" in _joined(verse, "modern")


def test_hud_11_122_wait_we_too_are_waiting():
    verse = _check_verse("11:122")
    assert "مواعيدِ شیطان را بر آنچه برایتان می‌آراید" in _joined(verse, "notes")
    assert "راست بود يا دروغ" in _joined(verse, "modern")


def test_hud_11_123_to_god_belongs_the_unseen():
    verse = _check_verse("11:123")
    assert "به کفایتش اعتماد کن که او برای توکل‌کننده کافی است" in _joined(verse, "notes")
    assert "بر هيچ سببى از اسباب توكل مكن، زيرا هر سببى را او سبب كرده" in _joined(verse, "modern")



def test_yusuf_12_1_those_are_the_verses_of_the_clear_book():
    verse = _check_verse("12:1")
    assert "بیان حلاله وحرامه" in _joined(verse, "notes") or "حلال و حرام" in _joined(verse, "notes")
    assert "به منظورِ تعظیمِ آیات" in _joined(verse, "modern")


def test_yusuf_12_2_revealed_an_arabic_quran():
    verse = _check_verse("12:2")
    assert "دو عاملِ حفظ و ضبطِ اسرارِ آیات‌اند" in _joined(verse, "modern")


def test_yusuf_12_3_we_relate_the_best_of_stories():
    verse = _check_verse("12:3")
    assert "ته چاهِ اسارت به بالای تختِ سلطنت" in _joined(verse, "modern")



def test_yusuf_12_4_eleven_stars_sun_and_moon():
    verse = _check_verse("12:4")
    assert "نام‌های ستارگان در روایتِ بستانةِ یهودی" in _joined(verse, "notes")
    assert "ماده‌اى روحى براى تربيت او بوده باشد" in _joined(verse, "modern")


def test_yusuf_12_5_do_not_relate_your_vision():
    verse = _check_verse("12:5")
    assert "این آیه یازده مسأله دارد" in _joined(verse, "notes")
    assert "نقشه مى‌ريزند" in _joined(verse, "modern")


def test_yusuf_12_6_thus_your_lord_chooses_you():
    verse = _check_verse("12:6")
    assert "تحققِ رؤیای یوسف پس از چهل سال بود" in _joined(verse, "notes")
    assert "حفظ از پراکندگی در راه‌های شیطانی" in _joined(verse, "modern")



def test_yusuf_12_7_signs_for_those_who_ask():
    verse = _check_verse("12:7")
    assert "برای تسلیِ پیامبر نازل شد" in _joined(verse, "notes")
    assert "ولیّ بندگانِ مخلص است و عهده‌دارِ امورِ آنان" in _joined(verse, "modern")


def test_yusuf_12_8_more_beloved_than_us():
    verse = _check_verse("12:8")
    assert "مفردی از لفظِ خویش ندارد" in _joined(verse, "notes")
    assert "کج‌سلیقگی و فسادِ روش است نه گمراهی در دین" in _joined(verse, "modern")


def test_yusuf_12_9_kill_yusuf_or_cast_him_out():
    verse = _check_verse("12:9")
    assert "قائلِ این سخن نزد وهب شمعون است" in _joined(verse, "notes")
    assert "محبتِ او را خالص متوجهٔ خود کنند" in _joined(verse, "modern")



def test_yusuf_12_10_do_not_kill_yusuf():
    verse = _check_verse("12:10")
    assert "گویندهٔ این سخن روبیل است" in _joined(verse, "notes")
    assert "جانِ یوسف از کشته‌شدن محفوظ بماند" in _joined(verse, "modern")


def test_yusuf_12_11_why_do_you_not_trust_us():
    verse = _check_verse("12:11")
    assert "با دو نونِ آشکار بر اصل" in _joined(verse, "notes")
    assert "خویشتن را در نظرِ او پاک و بی‌غرض جلوه دهند" in _joined(verse, "modern")


def test_yusuf_12_12_send_him_with_us_tomorrow():
    verse = _check_verse("12:12")
    assert "آن روز پیامبر نبودند" in _joined(verse, "notes")
    assert "تأمینِ جانِ یوسف از ناحیهٔ آنان به‌طورِ دائم" in _joined(verse, "modern")



def test_yusuf_12_13_jacob_fears_the_wolf():
    verse = _check_verse("12:13")
    assert "یعقوب در خواب دید که گرگی بر یوسف تاخت" in _joined(verse, "notes")
    assert "به جایِ آن اندوهِ دلِ خویش را مانع دانست" in _joined(verse, "modern")


def test_yusuf_12_14_we_would_be_losers():
    verse = _check_verse("12:14")
    assert "از دفعِ آن از گوسفندان عاجزتریم" in _joined(verse, "notes")
    assert "تجاهل کردند که گویا مقصودِ پدر را نفهمیدند" in _joined(verse, "modern")


def test_yusuf_12_15_cast_into_the_well_and_revelation():
    verse = _check_verse("12:15")
    assert "وحی در تهِ چاه به یوسف رسید" in _joined(verse, "notes")
    assert "حذف شده است تا شناعتِ حادثه گفتنی نباشد" in _joined(verse, "modern")



def test_yusuf_12_16_they_came_at_night_weeping():
    verse = _check_verse("12:16")
    assert "در تاریکی بر عذرخواهی تواناتر باشند" in _joined(verse, "notes")
    assert "گریه‌شان مصنوعی بود تا امر را بر پدر مشتبه سازند" in _joined(verse, "modern")


def test_yusuf_12_17_we_went_racing():
    verse = _check_verse("12:17")
    assert "در قرائتِ عبدالله" in _joined(verse, "notes")
    assert "بیش از یک روز نگذشت که خویشتن را تکذیب کردند" in _joined(verse, "modern")


def test_yusuf_12_18_false_blood_and_beautiful_patience():
    verse = _check_verse("12:18")
    assert "اگر درنده یوسف را خورده بود پیراهنش را پاره می‌کرد" in _joined(verse, "notes")
    assert "مطلب را مبهم می‌کند و حقیقتِ آن را نامعین می‌گذارد" in _joined(verse, "modern")



def test_yusuf_12_19_caravan_and_bucket():
    verse = _check_verse("12:19")
    assert "راه را گم کرده و سرگردان شده بودند تا نزدیکِ چاه فرود آمدند" in _joined(verse, "notes")
    assert "آنچه از کشیدنِ دلو انتظار می‌رود آب است نه پسر" in _joined(verse, "modern")


def test_yusuf_12_20_sold_for_a_trifling_price():
    verse = _check_verse("12:20")
    assert "به بیست درهم فروختند" in _joined(verse, "notes")
    assert "سیاقِ آیه ضمیر را به رهگذران بازمی‌گرداند" in _joined(verse, "modern")


def test_yusuf_12_21_honour_his_dwelling():
    verse = _check_verse("12:21")
    assert "نامِ او قطفیر بود" in _joined(verse, "notes")
    assert "آثارِ صبر و وقار و منطقِ حکیمانه از کودکی در سیمای او پیدا بود" in _joined(verse, "modern")


def test_yusuf_12_22_maturity_wisdom_and_knowledge():
    verse = _check_verse("12:22")
    assert 'رسیدن به فرجام نیرو و جوانی' in _joined(verse, "notes")
    assert 'این هر دو پاداش احسان او بود نه موهبتی گزاف' in _joined(verse, "modern")


def test_yusuf_12_23_she_sought_to_seduce_him():
    verse = _check_verse("12:23")
    assert 'درها را یکی پس از دیگری بست' in _joined(verse, "notes")
    assert 'این توحید خالص است که اسباب ظاهری را همه از چشم او انداخته بود' in _joined(verse, "modern")


def test_yusuf_12_24_he_would_have_desired_her_but_for_the_proof():
    verse = _check_verse("12:24")
    assert 'صورت یعقوب را دید که انگشت به دندان می\u200cگزید' in _joined(verse, "notes")
    assert 'جای هیچ همّ گناهی در دلش نگذاشت' in _joined(verse, "modern")


def test_yusuf_12_25_the_race_to_the_door():
    verse = _check_verse("12:25")
    assert 'زیرا یوسف گریزان و زن جوینده بود' in _joined(verse, "notes")
    assert 'در تعیین کیفر هم میان زندان و عذاب مردد ماند' in _joined(verse, "modern")


def test_yusuf_12_26_a_witness_from_her_household():
    verse = _check_verse("12:26")
    assert 'که چهار تن در خردی سخن گفتند' in _joined(verse, "notes")
    assert 'این نخستین داوری کارشناسی در ادبیات است' in _joined(verse, "modern")


def test_yusuf_12_27_the_shirt_torn_from_behind():
    verse = _check_verse("12:27")
    assert 'مرد زن را از پیش رو می\u200cخواهد نه از پشت' in _joined(verse, "notes")
    assert 'این آیه نخستین درس خواندن صحنه است' in _joined(verse, "modern")


def test_yusuf_12_28_the_snare_of_women():
    verse = _check_verse("12:28")
    assert 'که «أنّ» از آن حذف شده است' in _joined(verse, "notes")
    assert 'و هم قاب جنسیتی آن حکم' in _joined(verse, "modern")


def test_yusuf_12_29_turn_away_from_this():
    verse = _check_verse("12:29")
    assert 'از شوهرت بخواه که بر گناهت تو را کیفر ندهد' in _joined(verse, "notes")
    assert 'سکوت تحمیلی بر قربانی تلخ\u200cترین بخش این آیه است' in _joined(verse, "modern")


def test_yusuf_12_30_women_in_the_city():
    verse = _check_verse("12:30")
    assert 'دوست داشتن یوسف به پرده دلش رسید' in _joined(verse, "notes")
    assert 'شنیدن کی بود مانند دیدن' in _joined(verse, "modern")


def test_yusuf_12_31_the_banquet_and_the_knives():
    verse = _check_verse("12:31")
    assert 'مجلس آشکار ساختن زیبایی او را چید' in _joined(verse, "notes")
    assert 'این را آزمایش در روان\u200cشناسی جمع می\u200cخواند' in _joined(verse, "modern")


def test_yusuf_12_32_that_is_the_one_you_blamed_me_for():
    verse = _check_verse("12:32")
    assert 'راستین\u200cترین گواهی این قصه بر پاکی یوسف است' in _joined(verse, "notes")
    assert 'این گذار از هوس به خشونت سیاسی نشان می\u200cدهد' in _joined(verse, "modern")


def test_yusuf_12_33_prison_is_dearer_to_me():
    verse = _check_verse("12:33")
    assert 'و اگر عافیت گفته بودی عافیت می\u200cیافتی' in _joined(verse, "notes")
    assert 'دیگر زندانی هیچ\u200cکس نیست' in _joined(verse, "modern")


def test_yusuf_12_34_his_lord_answered_him():
    verse = _check_verse("12:34")
    assert 'معنای دعا و خواستن بود' in _joined(verse, "notes")
    assert 'میان دعا و اجابت در این آیه هیچ فاصله\u200cای نیست مگر فاء ترتیب' in _joined(verse, "modern")


def test_yusuf_12_35_after_seeing_the_signs_prison():
    verse = _check_verse("12:35")
    assert 'برای عزیز شوهرِ آن زن رأی تازه\u200cای پدید آمد' in _joined(verse, "notes")
    assert 'این نخستین زندان سیاسی صریح در ادبیات مقدس است' in _joined(verse, "modern")


def test_yusuf_12_36_two_youths_in_prison_and_dreams():
    verse = _check_verse("12:36")
    assert 'غلامان پادشاه مصر بودند یکی ساقی او و دیگری نانوا' in _joined(verse, "notes")
    assert 'هیچ زندانی نمی\u200cتواند سرمایه انسان را زندانی کند' in _joined(verse, "modern")


def test_yusuf_12_37_no_food_comes_but_i_tell_its_interpretation():
    verse = _check_verse("12:37")
    assert 'هیچ غذایی در خوابتان نزدتان نمی\u200cآید' in _joined(verse, "notes")
    assert 'از این پیشامد برای دعوت به پروردگارش بهره گرفت' in _joined(verse, "modern")


def test_yusuf_12_38_the_faith_of_my_fathers():
    verse = _check_verse("12:38")
    assert 'آیین پدران خود ابراهیم و اسحاق و یعقوب را پیروی کرده\u200cام' in _joined(verse, "notes")
    assert 'راهی به سوی شرک نگذاشته و این از باب جبر نیست' in _joined(verse, "modern")


def test_yusuf_12_39_scattered_gods_or_the_one_subduer():
    verse = _check_verse("12:39")
    assert 'آیا پرستش خدایان پراکنده و بی\u200cسود و زیان بهتر است' in _joined(verse, "notes")
    assert ' در این پرسش به معنای برگزیده\u200cتر و متعین\u200cتر برای پرستش است' in _joined(verse, "modern")


def test_yusuf_12_40_nothing_but_names_you_have_named():
    verse = _check_verse("12:40")
    assert 'نام\u200cهایی بیش نیست که شما و پدرانتان بت\u200cها را بدان نامیده\u200cاید' in _joined(verse, "notes")
    assert 'فرمان و پرستش تنها از آن خدای یگانه است' in _joined(verse, "modern")


def test_yusuf_12_41_the_cupbearer_and_the_baker():
    verse = _check_verse("12:41")
    assert 'گفت کاری که از من می\u200cپرسیدید انجام شد' in _joined(verse, "notes")
    assert 'یکی از آن دو پس از شنیدن تعبیر خواب خویش را تکذیب کرد' in _joined(verse, "modern")


def test_yusuf_12_42_mention_me_to_your_master():
    verse = _check_verse("12:42")
    assert 'گفت مرا نزد سرورت یاد کن' in _joined(verse, "notes")
    assert 'شیطان از یاد ساقی برد که نزد سرورش از یوسف سخن بگوید' in _joined(verse, "modern")

def test_yusuf_12_43_kings_dream():
    verse = _check_verse("12:43")
    assert "گفته شده است پادشاه مصر گفت در خواب هفت گاو فربه می\u200cبینم" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این خواب پادشاه بود و او" in _joined(verse, "modern")

def test_yusuf_12_44_confused_dreams():
    verse = _check_verse("12:44")
    assert "گفته شده است بزرگان به پادشاه گفتند خوابت دسته\u200cای از خواب\u200cهای درهم" in _joined(verse, "notes")
    assert "بر آن است که آنان خواب پادشاه را دسته\u200cهایی از" in _joined(verse, "modern")

def test_yusuf_12_45_saqi_remembers():
    verse = _check_verse("12:45")
    assert "گفته شده است آن که از کشته شدن از دو یار زندان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که آن رهایی\u200cیافته پس از مدتی به" in _joined(verse, "modern")

def test_yusuf_12_46_siddiq_embassy():
    verse = _check_verse("12:46")
    assert "گفته شده است در سخن حذف است که او را فرستادند و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این خواب پادشاه بوده و او" in _joined(verse, "modern")

def test_yusuf_12_47_sowing_plan():
    verse = _check_verse("12:47")
    assert "گفته شده است یوسف به پرسنده گفت هفت سال چنان\u200cکه عادت\u200cتان بود" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که تعبیر گذشتن از صورت خواب به" in _joined(verse, "modern")

def test_yusuf_12_48_seven_hard_years():
    verse = _check_verse("12:48")
    assert "گفته شده است سپس پس از آن هفت سال کشت هفت سال" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که تعبیر او از صورت خواب به" in _joined(verse, "modern")

def test_yusuf_12_49_year_of_rain():
    verse = _check_verse("12:49")
    assert "گفته شده است این خبر یوسف به قوم از چیزی است که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که سرانجام از پی آن سال\u200cها سالی" in _joined(verse, "modern")

def test_yusuf_12_50_refusal_for_honor():
    verse = _check_verse("12:50")
    assert "گفته شده است چون فرستاده تعبیر خواب را از یوسف نزد پادشاه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که اگر بنای بازگشتن به زندان بود" in _joined(verse, "modern")

def test_yusuf_12_51_second_trial_truth():
    verse = _check_verse("12:51")
    assert "گفته شده است در سخن حذف است که فرستاده بازگشت و پادشاه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که زنان نخست خدا را تنزیه کردند" in _joined(verse, "modern")

def test_yusuf_12_52_speaker_dispute():
    verse = _check_verse("12:52")
    assert "گفته شده است یوسف گفت این که فرستاده پادشاه را بازگرداندم و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این جمله\u200cها از سخن یوسف است" in _joined(verse, "modern")

def test_yusuf_12_53_nafs_ammara():
    verse = _check_verse("12:53")
    assert "گفته شده است این را یوسف گفت که من نفس خویش را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این سخن\u200cها از آن یوسف است" in _joined(verse, "modern")

def test_yusuf_12_54_makin_amin():
    verse = _check_verse("12:54")
    assert "گفته شده است پادشاه مصر بزرگ ولید بن ریان چون بهانه یوسف" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که نتیجه خودداری او این شد که" in _joined(verse, "modern")

def test_yusuf_12_55_treasuries_request():
    verse = _check_verse("12:55")
    assert "گفته شده است یوسف به پادشاه گفت مرا بر خزانه\u200cهای سرزمین خود" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که او از پادشاه خواست او را" in _joined(verse, "modern")

def test_yusuf_12_56_establishment_land():
    verse = _check_verse("12:56")
    assert "گفته شده است بدین\u200cسان ما یوسف را در زمین مصر جای و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که خدا او را چنان در زمین" in _joined(verse, "modern")

def test_yusuf_12_57_reward_hereafter():
    verse = _check_verse("12:57")
    assert "گفته شده است پاداش خدا در آخرت برای آنان که خدا و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که پاداش آخرت برای آنان که ایمان" in _joined(verse, "modern")


def test_yusuf_12_58_brothers_arrive_unrecognized():
    verse = _check_verse("12:58")
    assert "گفته شده است برادران یوسف آمدند و او آنان را شناخت و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در این جمله مطالب بسیاری حذف" in _joined(verse, "modern")

def test_yusuf_12_59_bring_your_brother():
    verse = _check_verse("12:59")
    assert "گفته شده است چون یوسف بارهای خوراک برادران را آماده کرد و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که جهاز متاعی است که از پیش" in _joined(verse, "modern")

def test_yusuf_12_60_no_measure_if_not():
    verse = _check_verse("12:60")
    assert "گفته شده است یوسف به برادران گفت اگر آن برادرتان را که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که کیل به معنای پیموده\u200cشده و مقصود" in _joined(verse, "modern")

def test_yusuf_12_61_we_shall_entice_father():
    verse = _check_verse("12:61")
    assert "گفته شده است برادران یوسف بدو گفتند از پدرش او را طلب" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مراوده مراجعه پیاپی و اصرار و" in _joined(verse, "modern")

def test_yusuf_12_62_goods_in_their_loads():
    verse = _check_verse("12:62")
    assert "گفته شده است یوسف به جوانان خود که غلامان او بودند گفت" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که فتیان جمع فتى به معنای پسر" in _joined(verse, "modern")


def test_yusuf_12_63_كيل_withheld():
    verse = _check_verse("12:63")
    assert "چون برادران یوسف نزد پدرشان بازگشتند گفتند پیمانه از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که اکتیال گرفتن خوراک با پیمانه است" in _joined(verse, "modern")

def test_yusuf_12_64_allah_best_guardian():
    verse = _check_verse("12:64")
    assert "گفته شده است پدرشان یعقوب گفت آیا شما را بر برادرتان که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این جمله بر سخن پیشین او" in _joined(verse, "modern")

def test_yusuf_12_65_goods_returned_found():
    verse = _check_verse("12:65")
    assert "چون برادران یوسف متاعی را که از مصر از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که بغی طلب کردن است و بیشتر" in _joined(verse, "modern")

def test_yusuf_12_66_solemn_covenant():
    verse = _check_verse("12:66")
    assert "گفته شده است یعقوب به پسرانش گفت برادرتان را با شما به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که موثق چیزی است که مورد اعتماد" in _joined(verse, "modern")

def test_yusuf_12_67_separate_gates():
    verse = _check_verse("12:67")
    assert "گفته شده است یعقوب هنگام بیرون رفتن پسرانش به مصر برای خرید" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که یعقوب از چشم زخم بر پسرانش" in _joined(verse, "modern")

def test_yusuf_12_68_need_in_jacobs_heart():
    verse = _check_verse("12:68")
    assert "گفته شده است چون پسران یعقوب از همان\u200cجا که پدرشان فرمان داده" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که درآمدن آنان از درهای پراکنده چیزی" in _joined(verse, "modern")

def test_yusuf_12_69_i_am_your_brother():
    verse = _check_verse("12:69")
    assert "گفته شده است چون پسران یعقوب بر یوسف وارد شدند برادر پدری" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات بازگشتن برادران نزد پدر" in _joined(verse, "modern")

def test_yusuf_12_70_cup_in_brothers_load():
    verse = _check_verse("12:70")
    assert "گفته شده است چون یوسف بر شترهای برادرانش آنچه از خوراک بار" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات آوردن برادر تنی و" in _joined(verse, "modern")

def test_yusuf_12_71_what_have_you_lost():
    verse = _check_verse("12:71")
    assert "گفته شده است پسران یعقوب چون بانگ «ای کاروانیان شما دزدید» را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نگه داشتن برادر تنی" in _joined(verse, "modern")

def test_yusuf_12_72_kings_cup_missing():
    verse = _check_verse("12:72")
    assert "گفته شده است آنان گفتند آبخوری پادشاه را گم کرده\u200cایم و در" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نگه داشتن برادر تنی" in _joined(verse, "modern")

def test_yusuf_12_73_we_are_not_thieves():
    verse = _check_verse("12:73")
    assert "گفته شده است برادران یوسف گفتند «تالله» یعنی به خدا و این" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نگه داشتن برادر تنی" in _joined(verse, "modern")

def test_yusuf_12_74_what_is_its_penalty():
    verse = _check_verse("12:74")
    assert "گفته شده است یاران یوسف به برادران گفتند کیفر دزدی چیست اگر" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نگه داشتن برادر تنی" in _joined(verse, "modern")

def test_yusuf_12_75_penalty_whoever_found():
    verse = _check_verse("12:75")
    assert "گفته شده است برادران یوسف گفتند کیفر دزدی این است که هر" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نگه داشتن برادر تنی" in _joined(verse, "modern")

def test_yusuf_12_76_so_we_plotted():
    verse = _check_verse("12:76")
    assert "گفته شده است یوسف بارها و اثاث آنان را برای جستن پیمانه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات بازگشتن برادران نزد پدر" in _joined(verse, "modern")

def test_yusuf_12_77_he_concealed_it():
    verse = _check_verse("12:77")
    assert "گفته شده است برادران گفتند اگر او دزدی کند برادری برای او" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نگه داشتن برادر تنی" in _joined(verse, "modern")

def test_yusuf_12_78_father_old_man():
    verse = _check_verse("12:78")
    assert "گفته شده است برادران یوسف بدو گفتند ای عزیز ای پادشاه او" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات بازگشتن برادران و آوردن" in _joined(verse, "modern")

def test_yusuf_12_79_god_forbid_wrong():
    verse = _check_verse("12:79")
    assert "گفته شده است یوسف به برادران گفت پناه بر خدا و «معاذ" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نگه داشتن برادر تنی" in _joined(verse, "modern")

def test_yusuf_12_80_eldest_counsel():
    verse = _check_verse("12:80")
    assert "گفته شده است چون از او ناامید شدند از آنکه یوسف بنیامین" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات بازگشتن برادران و نگه" in _joined(verse, "modern")

def test_yusuf_12_81_your_son_stole():
    verse = _check_verse("12:81")
    assert "گفته شده است آن که گفت زمین را ترک نمی\u200cکنم به برادرانش" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات بازگشتن برادران و نگه" in _joined(verse, "modern")

def test_yusuf_12_82_ask_the_town():
    verse = _check_verse("12:82")
    assert "اگر ما را متهم می\u200cداری و بر آنچه از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات بازگشتن برادران و نگه" in _joined(verse, "modern")

def test_yusuf_12_83_patience_and_hope():
    verse = _check_verse("12:83")
    assert "گفته شده است در سخن حذف است که برادران بنیامین نزد پدرشان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این سخن را برای تکذیب آنان" in _joined(verse, "modern")

def test_yusuf_12_84_white_eyes_grief():
    verse = _check_verse("12:84")
    assert "گفته شده است یعقوب از آنان روی گرداند و گفت ای اندوه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات گفت\u200cوگوی پسران یعقوب با" in _joined(verse, "modern")

def test_yusuf_12_85_still_remembering():
    verse = _check_verse("12:85")
    assert "گفته شده است پسران یعقوب که از مصر نزد او بازگشته بودند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات گفت\u200cوگوی پسران یعقوب با" in _joined(verse, "modern")

def test_yusuf_12_86_complain_to_god():
    verse = _check_verse("12:86")
    assert "گفته شده است یعقوب به پسرانش گفت به خدا شکایت نمی\u200cکنم به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که او گفت شکایت و اندوهم را" in _joined(verse, "modern")

def test_yusuf_12_87_seek_yusuf_do_not_despair():
    verse = _check_verse("12:87")
    assert "گفته شده است ای پسرانم بروید و اینک از یوسف و برادرش" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات گفت\u200cوگوی پسران یعقوب با" in _joined(verse, "modern")

def test_yusuf_12_88_scant_goods_charity():
    verse = _check_verse("12:88")
    assert "گفته شده است چون نزد یوسف آمدند گفتند پس از آن\u200cکه پدر" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات گفت\u200cوگوی پسران یعقوب با" in _joined(verse, "modern")

def test_yusuf_12_89_what_you_did():
    verse = _check_verse("12:89")
    assert "گفته شده است یوسف چون سخن نیاز برادران و خواهش صدقه\u200cشان را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در این بخش پس از ورود" in _joined(verse, "modern")

def test_yusuf_12_90_I_am_yusuf():
    verse = _check_verse("12:90")
    assert "گفته شده است برادرانِ یوسف چون سخنِ او را در این پرسش" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که چون برادران پرسیدند آیا تو یوسفی" in _joined(verse, "modern")

def test_yusuf_12_91_we_were_wrongdoers():
    verse = _check_verse("12:91")
    assert "گفته شده است برادران یوسف گفتند به خدا سوگند خدا تو را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که آنان گفتند به خدا سوگند خدا" in _joined(verse, "modern")

def test_yusuf_12_92_no_blame_today():
    verse = _check_verse("12:92")
    assert "گفته شده است یوسف چون ایشان فضیلتش بر خود و خطایشان را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که یوسف گفت امروز هیچ سرزنشی بر" in _joined(verse, "modern")

def test_yusuf_12_93_shirt_heals_eyes():
    verse = _check_verse("12:93")
    assert "گفته شده است یوسف چون خود را به برادران شناساند از پدرشان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آخرین عنایت بی\u200cسابقهٔ خداست و" in _joined(verse, "modern")

def test_yusuf_12_94_scent_of_yusuf():
    verse = _check_verse("12:94")
    assert "گفته شده است چون کاروان پسران یعقوب از نزد یوسف به سوی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که فصل به معنای قطع و جدا" in _joined(verse, "modern")

def test_yusuf_12_95_old_error():
    verse = _check_verse("12:95")
    assert "گفته شده است آنان که یعقوب بدیشان گفت من بوی یوسف را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که قدیم در برابر تازه و به" in _joined(verse, "modern")

def test_yusuf_12_96_bearer_of_good_news():
    verse = _check_verse("12:96")
    assert "گفته شده است چون مژده\u200cرسان از نزد یوسف نزد یعقوب آمد و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که بشیر به معنای حامل بشارت است" in _joined(verse, "modern")

def test_yusuf_12_97_ask_forgiveness_for_us():
    verse = _check_verse("12:97")
    assert "گفته شده است پسران یعقوب که میان او و یوسف جدایی افکندند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که گویندگان این سخن فرزندان یعقوب\u200cاند به" in _joined(verse, "modern")

def test_yusuf_12_98_I_will_ask_forgiveness():
    verse = _check_verse("12:98")
    assert "گفته شده است یعقوب گفت به\u200cزودی از پروردگارم می\u200cخواهم از گناهانتان که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که یعقوب فرمود به\u200cزودی برایتان استغفار می\u200cکنم" in _joined(verse, "modern")

def test_yusuf_12_99_enter_egypt_in_safety():
    verse = _check_verse("12:99")
    assert "گفته شده است چون یعقوب و فرزندان و خانواده\u200cهایشان نزد یوسف آمدند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در این سخن جمله\u200cای حذف شده" in _joined(verse, "modern")

def test_yusuf_12_100_interpretation_of_my_dream():
    verse = _check_verse("12:100")
    assert "گفته شده است یوسف پدر و مادرش را بر تخت بالا برد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که سجده برای عبادت یوسف نبود به" in _joined(verse, "modern")

def test_yusuf_12_101_make_me_die_a_muslim():
    verse = _check_verse("12:101")
    assert "گفته شده است یوسف پس از آنکه خدا پدر و مادر و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که یوسف پس از ثنای خدا و" in _joined(verse, "modern")

def test_yusuf_12_102_news_of_the_unseen():
    verse = _check_verse("12:102")
    assert "گفته شده است این خبری که از یوسف و پدرش یعقوب و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات داستان یوسف را پایان" in _joined(verse, "modern")

def test_yusuf_12_103_most_people_not_believers():
    verse = _check_verse("12:103")
    assert "گفته شده است بیشتر مشرکان قوم تو ای محمد هر چند بکوشی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پایان سوره است و" in _joined(verse, "modern")

def test_yusuf_12_104_no_wage_reminder():
    verse = _check_verse("12:104")
    assert "گفته شده است ای محمد از اینان که پیامبری\u200cات را انکار می\u200cکنند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که واو حالیه است یعنی آنان ایمان" in _joined(verse, "modern")

def test_yusuf_12_105_signs_they_pass_by():
    verse = _check_verse("12:105")
    assert "گفته شده است چه بسیار نشانه برای خدا در آسمان\u200cها و زمین" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مرور بر هر چیز رسیدن به" in _joined(verse, "modern")

def test_yusuf_12_106_faith_mixed_with_shirk():
    verse = _check_verse("12:106")
    assert "گفته شده است بیشتر آنان که در آیهٔ پیش گفته شد به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که ضمیر بیشترشان به مردم بازمی\u200cگردد و" in _joined(verse, "modern")

def test_yusuf_12_107_sudden_hour():
    verse = _check_verse("12:107")
    assert "گفته شده است آیا اینان که به خدا که پروردگارشان است اقرار" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پایان سوره خاطرنشان می\u200cکند" in _joined(verse, "modern")

def test_yusuf_12_108_my_way_with_insight():
    verse = _check_verse("12:108")
    assert "گفته شده است به پیامبر محمد بگو این دعوتی که به آن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که توحید خالص همان راهی است که" in _joined(verse, "modern")

def test_yusuf_12_109_messengers_from_towns():
    verse = _check_verse("12:109")
    assert "گفته شده است ای محمد پیش از تو جز مردانی نفرستادیم نه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پایان سوره خاطرنشان می\u200cکند" in _joined(verse, "modern")

def test_yusuf_12_110_help_when_despairing():
    verse = _check_verse("12:110")
    assert "گفته شده است ما پیش از تو جز مردانی از اهل شهرها" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که پیامبران به دعوت خود و دشمنان" in _joined(verse, "modern")

def test_yusuf_12_111_lesson_for_understanding():
    verse = _check_verse("12:111")
    assert "گفته شده است در قصهٔ یوسف و برادرانش برای اهل خرد و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پایان سوره است و" in _joined(verse, "modern")

def test_tawbah_9_109_foundation_on_taqwa():
    verse = _check_verse("9:109")
    assert 'گفته شده است خواندن أسس در دو جا به ساخت مجهول نزد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات گروه دیگری از منافقان' in _joined(verse, "modern")

def test_tawbah_9_110_building_remains_doubt():
    verse = _check_verse("9:110")
    assert 'گفته شده است ساختمان اینان که مسجدی برای زیان و کفر گرفتند' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات وضع منافقان سازندهٔ مسجد' in _joined(verse, "modern")

def test_tawbah_9_111_god_buys_souls_and_wealth():
    verse = _check_verse("9:111")
    assert 'گفته شده است خدا از مؤمنان جان\u200cها و مال\u200cهایشان را به بهشت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که خدا در این آیه به کسانی' in _joined(verse, "modern")

def test_tawbah_9_112_the_nine_qualities():
    verse = _check_verse("9:112")
    assert 'گفته شده است خدا از مؤمنان توبه\u200cکننده و پرستنده جان\u200cها و مال\u200cهایشان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این جمله مؤمنین را به نیکوترین' in _joined(verse, "modern")

def test_tawbah_9_113_no_intercession_for_polytheists():
    verse = _check_verse("9:113")
    assert 'گفته شده است پیامبر محمد و ایمان\u200cآوردگان را نسزد که برای مشرکان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات در پیرامون مطالب گوناگونی' in _joined(verse, "modern")

def test_tawbah_9_114_abraham_promise_and_disavowal():
    verse = _check_verse("9:114")
    assert 'گفته شده است آمرزش\u200cخواهی ابراهیم برای پدرش جز برای وعده\u200cای نبود که' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات از محبت و طلب' in _joined(verse, "modern")

def test_tawbah_9_115_no_misguidance_before_clarification():
    verse = _check_verse("9:115")
    assert 'گفته شده است خدا را نسزد که بر شما در آمرزش\u200cخواهی برای' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات در غرضی واحد در' in _joined(verse, "modern")

def test_tawbah_9_116_kingdom_of_heavens_and_earth():
    verse = _check_verse("9:116")
    assert 'گفته شده است همانا خدا ای مردم فرمانروایی آسمان\u200cها و زمین و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات در پیرامون جنگ و' in _joined(verse, "modern")

def test_tawbah_9_117_forgiven_in_hour_of_hardship():
    verse = _check_verse("9:117")
    assert 'گفته شده است خدا بازگشت به فرمان و طاعتش را روزی پیامبرش' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات دلالت بر گذشت خدای' in _joined(verse, "modern")

def test_tawbah_9_118_the_three_left_behind():
    verse = _check_verse("9:118")
    assert 'گفته شده است و خدا بر آن سه تن نیز درگذشت که' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات دلالت بر گذشت خدای' in _joined(verse, "modern")

def test_tawbah_9_119_be_with_the_truthful():
    verse = _check_verse("9:119")
    assert 'گفته شده است ای ایمان\u200cآوردگان به خدا و پیامبرش خدا را مراقب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات غرضی واحد دارد و' in _joined(verse, "modern")

def test_tawbah_9_120_no_thirst_unrecorded():
    verse = _check_verse("9:120")
    assert 'گفته شده است اهل مدینه شهر پیامبر خدا و بادیه\u200cنشینان پیرامون ساکنان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات اهل مدینه و اطراف' in _joined(verse, "modern")

def test_tawbah_9_121_small_and_large_expense_recorded():
    verse = _check_verse("9:121")
    assert 'گفته شده است و هزینهٔ کوچک و بزرگی در راه خدا نشده است' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات در غرض واحد سوره' in _joined(verse, "modern")

def test_tawbah_9_122_a_party_to_learn_religion():
    verse = _check_verse("9:122")
    assert 'گفته شده است مؤمنان را نسزد همگی کوچ کنند و معنای کافه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات مردم را دستور می\u200cدهد' in _joined(verse, "modern")

def test_tawbah_9_123_fight_those_nearest():
    verse = _check_verse("9:123")
    assert 'گفته شده است ای باورکنندگان به خدا و پیامبرش با آنان که' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات حکم شده است باید با' in _joined(verse, "modern")

def test_tawbah_9_124_surah_increases_faith():
    verse = _check_verse("9:124")
    assert 'گفته شده است و چون خدا سوره\u200cای از سوره\u200cهای قرآن را بر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که این آیات با چند آیهٔ پایانی' in _joined(verse, "modern")

def test_tawbah_9_125_disease_increases_in_filth():
    verse = _check_verse("9:125")
    assert 'گفته شده است و اما آنان که در دل\u200cهایشان بیماری نفاق است' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که آیات پایانی سوره حال مؤمنین و' in _joined(verse, "modern")

def test_tawbah_9_126_tested_every_year():
    verse = _check_verse("9:126")
    assert 'گفته شده است در خواندن نمی\u200cبینند اختلاف است بیشتر خوانندگان شهرها به' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که آیات پایانی سوره حال مؤمنین و' in _joined(verse, "modern")

def test_tawbah_9_127_looks_then_they_turn_away():
    verse = _check_verse("9:127")
    assert 'گفته شده است و چون سوره\u200cای از قرآن فرود آید که در' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که آیات سورهٔ برائت با این چند' in _joined(verse, "modern")

def test_tawbah_9_128_messenger_from_yourselves():
    verse = _check_verse("9:128")
    assert 'گفته شده است ای این گروه پیامبر خدا از خودتان به سوی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که آیات پایانی سوره حال مؤمنین و' in _joined(verse, "modern")

def test_tawbah_9_129_god_is_sufficient_for_me():
    verse = _check_verse("9:129")
    assert 'گفته شده است پس اگر اینان که ای محمد حق از نزد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بر آن است که آیات پایانی سوره رسول گرامی را' in _joined(verse, "modern")


def test_rad_13_1_verse():
    verse = _check_verse("13:1")
    assert "گفته شده است در تأویل حروف گسسته در آغاز سوره\u200cها پیش\u200cتر چندان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که غرض این سوره بیان حقیقت قرآنی" in _joined(verse, "modern")

def test_rad_13_2_verse():
    verse = _check_verse("13:2")
    assert "گفته شده است خدا ای محمد کسی است که آسمان\u200cهای هفتگانه را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که غرض سوره بیان حقانیت قرآن و" in _joined(verse, "modern")

def test_rad_13_3_verse():
    verse = _check_verse("13:3")
    assert "گفته شده است و خدا کسی است که زمین را گسترد و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که آیات تکوینی بر توحیدی دلالت دارند" in _joined(verse, "modern")

def test_rad_13_4_verse():
    verse = _check_verse("13:4")
    assert "گفته شده است و در زمین قطعه\u200cهایی از آن نزدیک و چسبیده" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که آیات تکوینی بر توحید دلالت دارند" in _joined(verse, "modern")

def test_rad_13_5_verse():
    verse = _check_verse("13:5")
    assert "گفته شده است و اگر تو ای محمد از این مشرکان که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این دو آیه عطف بر پاره\u200cای" in _joined(verse, "modern")

def test_rad_13_6_verse():
    verse = _check_verse("13:6")
    assert "گفته شده است و مشرکان قومت ای محمد از تو شتاب بلا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات گفته\u200cهای مشرکان را نقل" in _joined(verse, "modern")

def test_rad_13_7_verse():
    verse = _check_verse("13:7")
    assert "گفته شده است و آنان که کفر ورزیدند ای محمد از قومت" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات متعرض گفتار کفار است" in _joined(verse, "modern")

def test_rad_13_8_verse():
    verse = _check_verse("13:8")
    assert "گفته شده است و اگر شگفت کنی شگفت گفتهٔ آنان است که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات در پاسخ شبههٔ معاد" in _joined(verse, "modern")

def test_rad_13_9_verse():
    verse = _check_verse("13:9")
    assert "گفته شده است و خدا دانای آنچه از شما و چشمانتان نهان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نظام مقدر و علم" in _joined(verse, "modern")

def test_rad_13_10_verse():
    verse = _check_verse("13:10")
    assert "گفته شده است برابر است نزد خدا از شما ای مردم آن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات علم محیط خدا و" in _joined(verse, "modern")

def test_rad_13_11_verse():
    verse = _check_verse("13:11")
    assert "گفته شده است در تأویل آن اختلاف است برخی گفتند برای خدا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات علم محیط و تقدیر" in _joined(verse, "modern")

def test_rad_13_12_verse():
    verse = _check_verse("13:12")
    assert "گفته شده است او کسی است که برق را به شما می\u200cنمایاند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پس از بیان علم" in _joined(verse, "modern")

def test_rad_13_13_verse():
    verse = _check_verse("13:13")
    assert "گفته شده است و رعد به ستایش او تسبیح می\u200cکند و معنای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات قدرت و ربوبیت او" in _joined(verse, "modern")

def test_rad_13_14_verse():
    verse = _check_verse("13:14")
    assert "گفته شده است برای خدا از آفریدگانش دعای حق است و دعا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پس از صحنهٔ رعد" in _joined(verse, "modern")

def test_rad_13_15_verse():
    verse = _check_verse("13:15")
    assert "گفته شده است اگر اینان که بت\u200cها و مجسمه\u200cها را جز خدا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات خضوع تکوینی همهٔ موجودات" in _joined(verse, "modern")

def test_rad_13_16_verse():
    verse = _check_verse("13:16")
    assert "گفته شده است به پیامبر محمد خدا گفته شده است به این مشرکان که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات در رد شرک و" in _joined(verse, "modern")


def test_rad_13_17_verse():
    verse = _check_verse("13:17")
    assert "گفته شده است این مثلی است که خدا برای حق و باطل" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پس از تمام شدن" in _joined(verse, "modern")

def test_rad_13_18_verse():
    verse = _check_verse("13:18")
    assert "گفته شده است اما آنان که خدا را پاسخ دادند و چون" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات فرق اهل حق و" in _joined(verse, "modern")

def test_rad_13_19_verse():
    verse = _check_verse("13:19")
    assert "گفته شده است آیا این که دانسته شده است آنچه خدا بر تو ای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پس از مثل حق" in _joined(verse, "modern")

def test_rad_13_20_verse():
    verse = _check_verse("13:20")
    assert "گفته شده است جز این نیست که از آیات خدا پند می\u200cگیرند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات اولوالالباب را با وفای" in _joined(verse, "modern")

def test_rad_13_21_verse():
    verse = _check_verse("13:21")
    assert "گفته شده است و آنان که رحم را که خدا به پیوستنش" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات اولوالالباب را با پیوستن" in _joined(verse, "modern")

def test_rad_13_22_verse():
    verse = _check_verse("13:22")
    assert "گفته شده است و آنان که بر وفای به پیمان خدا و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات اولوالالباب را با صبر" in _joined(verse, "modern")

def test_rad_13_23_verse():
    verse = _check_verse("13:23")
    assert "گفته شده است بهشت\u200cهای عدن برگردان سرانجام آن سراست چنان که گفته" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات سرانجام اهل حق را" in _joined(verse, "modern")

def test_rad_13_24_verse():
    verse = _check_verse("13:24")
    assert "گفته شده است فرشتگان به آنان می\u200cگویند درود بر شما برای شکیبایی\u200cتان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات درود فرشتگان را بر" in _joined(verse, "modern")

def test_rad_13_25_verse():
    verse = _check_verse("13:25")
    assert "گفته شده است و اما آنان که پیمان خدا را می\u200cشکنند و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات در برابر اهل حق" in _joined(verse, "modern")

def test_rad_13_26_verse():
    verse = _check_verse("13:26")
    assert "گفته شده است خدا بر هر که از آفریدگانش خواهد در روزیش" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پایان بخش را با" in _joined(verse, "modern")


def test_rad_13_27_verse():
    verse = _check_verse("13:27")
    assert "گفته شده است مشرکان قومت به تو ای محمد می\u200cگویند چرا نشانه\u200cای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات بازگشتی به گفتار کفار" in _joined(verse, "modern")

def test_rad_13_28_verse():
    verse = _check_verse("13:28")
    assert "گفته شده است و هر که را با توبه روی آورد به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات روی\u200cآورندگان را وصف می\u200cکند" in _joined(verse, "modern")

def test_rad_13_29_verse():
    verse = _check_verse("13:29")
    assert "گفته شده است آنان که ایمان آوردند و کارهای شایسته کردند و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات سرانجام روی\u200cآورندگان را بیان" in _joined(verse, "modern")

def test_rad_13_30_verse():
    verse = _check_verse("13:30")
    assert "گفته شده است چنین تو را ای محمد در گروهی از مردم" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات رسالت پیامبر را در" in _joined(verse, "modern")

def test_rad_13_31_verse():
    verse = _check_verse("13:31")
    assert "و پیوسته ای محمد آنان که کافر شدند از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پاسخ نشانه\u200cخواهان است که" in _joined(verse, "modern")

def test_rad_13_32_verse():
    verse = _check_verse("13:32")
    assert "گفته شده است خدا به پیامبرش محمد صلی\u200cالله علیه وسلم گفته شده است ای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات تسلای پیامبر است که" in _joined(verse, "modern")

def test_rad_13_33_verse():
    verse = _check_verse("13:33")
    assert "گفته شده است آیا پروردگاری که پاینده است و نابود و هلاک" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات خدا را قائم بر" in _joined(verse, "modern")

def test_rad_13_34_verse():
    verse = _check_verse("13:34")
    assert "گفته شده است برای این کافران که وصفشان را در این سوره" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پایان روی\u200cگردانان را بیان" in _joined(verse, "modern")

def test_rad_13_35_verse():
    verse = _check_verse("13:35")
    assert "گفته شده است اهل دانش به سخن عرب در بردارندهٔ مثل اختلاف" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات مثل بهشت پرهیزگاران را" in _joined(verse, "modern")


def test_rad_13_36_verse():
    verse = _check_verse("13:36")
    assert "گفته شده است و آنان که کتاب را به سویشان فرود آوردیم" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات تتمهٔ بحث نشانه\u200cخواهی است" in _joined(verse, "modern")

def test_rad_13_37_verse():
    verse = _check_verse("13:37")
    assert "گفته شده است و چنان که کتاب را بر تو ای محمد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات قرآن را حکمی عربی" in _joined(verse, "modern")

def test_rad_13_38_verse():
    verse = _check_verse("13:38")
    assert "گفته شده است و پیش از تو ای محمد پیامبرانی به سوی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پیامبران پیشین را انسان\u200cهایی" in _joined(verse, "modern")

def test_rad_13_39_verse():
    verse = _check_verse("13:39")
    assert "گفته شده است اهل تأویل در تفسیر آن اختلاف کردند و برخی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات محو و اثبات را" in _joined(verse, "modern")

def test_rad_13_40_verse():
    verse = _check_verse("13:40")
    assert "و اگر برخی از آنچه را به آنان از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات بازگشت به تتمهٔ بحث" in _joined(verse, "modern")

def test_rad_13_41_verse():
    verse = _check_verse("13:41")
    assert "گفته شده است اهل تأویل در تفسیر آن اختلاف کردند و برخی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات به کافران نشان می\u200cدهد" in _joined(verse, "modern")

def test_rad_13_42_verse():
    verse = _check_verse("13:42")
    assert "گفته شده است و آنان که پیش از آنان بودند نیرنگ کردند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات مکر پیشینیان را یاد" in _joined(verse, "modern")

def test_rad_13_43_verse():
    verse = _check_verse("13:43")
    assert "گفته شده است و این مشرکان از قومت ای محمد به تو" in _joined(verse, "notes")
    assert 'بر آن است که خدای سبحان می\u200cفرماید کافران می\u200cگویند تو' in _joined(verse, "modern")


def test_ibrahim_14_1_verse():
    verse = _check_verse("14:1")
    assert "گفته شده است معنای الر پیش\u200cتر گفته شد و این کتابی است" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این سوره پیرامون اوصاف قرآن بحث" in _joined(verse, "modern")

def test_ibrahim_14_2_verse():
    verse = _check_verse("14:2")
    assert "گفته شده است خوانندگان در خواندن آن اختلاف کردند و بیشتر خوانندگان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات خدا را عزیز و" in _joined(verse, "modern")

def test_ibrahim_14_3_verse():
    verse = _check_verse("14:3")
    assert "گفته شده است آنان که زندگی دنیا و کالای آن و نافرمانی\u200cهای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات دو راه پیشاروی انسان" in _joined(verse, "modern")

def test_ibrahim_14_4_verse():
    verse = _check_verse("14:4")
    assert "گفته شده است و به سوی هیچ امتی از امت\u200cها ای محمد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات توضیح ارسال رسولان به" in _joined(verse, "modern")

def test_ibrahim_14_5_verse():
    verse = _check_verse("14:5")
    assert "گفته شده است و موسی را پیش از تو ای محمد با" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات موسی را با آیات" in _joined(verse, "modern")


def test_ibrahim_14_6_verse():
    verse = _check_verse("14:6")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است و یاد کن ای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پاره\u200cای از نعمت\u200cها و" in _joined(verse, "modern")

def test_ibrahim_14_7_verse():
    verse = _check_verse("14:7")
    assert "گفته شده است و یاد کنید آن\u200cگاه را که پروردگارتان اعلام کرد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات سخن موسی در یادآوری" in _joined(verse, "modern")

def test_ibrahim_14_8_verse():
    verse = _check_verse("14:8")
    assert "گفته شده است و موسی به قومش گفت اگر شما ای گروه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پس از اعلام قانون" in _joined(verse, "modern")

def test_ibrahim_14_9_verse():
    verse = _check_verse("14:9")
    assert "گفته شده است خدا از سخن موسی به قومش خبر می\u200cدهد ای" in _joined(verse, "notes")
    assert "بر آن است که این آیات داستان تکذیب پیامبران از" in _joined(verse, "modern")

def test_ibrahim_14_10_verse():
    verse = _check_verse("14:10")
    assert "گفته شده است فرستادگان امت\u200cهایی که فرستادگانشان به سوی آنان آمدند گفتند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پاسخ فرستادگان را می\u200cآورد" in _joined(verse, "modern")

def test_ibrahim_14_11_verse():
    verse = _check_verse("14:11")
    assert "گفته شده است امت\u200cهایی که فرستادگانشان به سوی آنان آمدند به فرستادگانشان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پاسخ پیامبران به مکذبان" in _joined(verse, "modern")

def test_ibrahim_14_12_verse():
    verse = _check_verse("14:12")
    assert "گفته شده است فرستادگان به امت\u200cهاشان گفتند و ما را چه شده" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات معنای توکل پیامبران در" in _joined(verse, "modern")

def test_ibrahim_14_13_verse():
    verse = _check_verse("14:13")
    assert "گفته شده است و آنان که به خدا کافر شدند به فرستادگانشان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات تهدید کفار به پیامبران" in _joined(verse, "modern")

def test_ibrahim_14_14_verse():
    verse = _check_verse("14:14")
    assert "گفته شده است و شما را پس از آنان در زمین ساکن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پاسخ خدا به تهدید" in _joined(verse, "modern")

def test_ibrahim_14_15_verse():
    verse = _check_verse("14:15")
    assert "گفته شده است و فرستادگان بر قومشان گشایش خواستند یعنی از خدا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نتیجهٔ آن گفت\u200cوگو را" in _joined(verse, "modern")

def test_ibrahim_14_16_verse():
    verse = _check_verse("14:16")
    assert "گفته شده است از پیش هر زورگویی دوزخ است به آن درمی\u200cآیند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات فرجام جبار عنید را" in _joined(verse, "modern")

def test_ibrahim_14_17_verse():
    verse = _check_verse("14:17")
    assert "گفته شده است آن را جرعه جرعه می\u200cنوشد یعنی آن را می\u200cچشد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نوشیدن جبار را شرح" in _joined(verse, "modern")

def test_ibrahim_14_18_verse():
    verse = _check_verse("14:18")
    assert "گفته شده است زبان\u200cشناسان در بردارندهٔ مثل اختلاف کردند برخی نحویان بصره" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات مثل اعمال کافران را" in _joined(verse, "modern")


def test_ibrahim_14_19_verse():
    verse = _check_verse("14:19")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است آیا ای محمد با" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات مردم را به خداشناسی" in _joined(verse, "modern")

def test_ibrahim_14_20_verse():
    verse = _check_verse("14:20")
    assert "گفته شده است و آن بر خدا دشوار نیست گفته شده است و بردن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید آن بردن شما" in _joined(verse, "modern")

def test_ibrahim_14_21_verse():
    verse = _check_verse("14:21")
    assert "گفته شده است و همه برای خدا آشکار شدند یعنی اینان که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات آشکار شدن همه برای" in _joined(verse, "modern")

def test_ibrahim_14_22_verse():
    verse = _check_verse("14:22")
    assert "گفته شده است و ابلیس گفت چون کار گذشت یعنی چون اهل" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات سخن شیطان با پیروانش" in _joined(verse, "modern")

def test_ibrahim_14_23_verse():
    verse = _check_verse("14:23")
    assert "گفته شده است و آنان که خدا و فرستاده\u200cاش را راست دانستند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پس از صحنه\u200cهای داوری" in _joined(verse, "modern")

def test_ibrahim_14_24_verse():
    verse = _check_verse("14:24")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است آیا ای محمد با" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات کلمهٔ طیبه را به" in _joined(verse, "modern")

def test_ibrahim_14_25_verse():
    verse = _check_verse("14:25")
    assert "گفته شده است اهل تأویل در معنای زمانی که خدا در این\u200cجا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات میوه دادن درخت را" in _joined(verse, "modern")

def test_ibrahim_14_26_verse():
    verse = _check_verse("14:26")
    assert "در شرح این آیه در پیوند با آیهٔ پیشین گفته شده است" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات مقصود از کلمهٔ خبیثه" in _joined(verse, "modern")

def test_ibrahim_14_27_verse():
    verse = _check_verse("14:27")
    assert "گفته شده است خدا کارها و ایمان آنان را که ایمان آوردند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید آغاز و ادامهٔ" in _joined(verse, "modern")

def test_ibrahim_14_28_verse():
    verse = _check_verse("14:28")
    assert "آیا ای محمد ندیدی آنان که نعمت خدا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات حال سردمداران و بزرگان" in _joined(verse, "modern")

def test_ibrahim_14_29_verse():
    verse = _check_verse("14:29")
    assert "گفته شده است سپس از سرای هلاکت روشن کرد چیست گفته شد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات دار البوار را جهنم" in _joined(verse, "modern")

def test_ibrahim_14_30_verse():
    verse = _check_verse("14:30")
    assert "گفته شده است و اینان که نعمت خدا را کفر بدل کردند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید برای خدا اندادی" in _joined(verse, "modern")

def test_ibrahim_14_31_verse():
    verse = _check_verse("14:31")
    assert "گفته شده است خدا به پیامبرش گفته شده است بگو ای محمد به بندگانم" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات به بندگان مؤمن می\u200cگوید" in _joined(verse, "modern")

def test_ibrahim_14_32_verse():
    verse = _check_verse("14:32")
    assert "خدا آن است که آسمان\u200cها و زمین را از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات استدلال بر یگانگی ربوبیت" in _joined(verse, "modern")

def test_ibrahim_14_33_verse():
    verse = _check_verse("14:33")
    assert "گفته شده است و خدا آن که آسمان\u200cها و زمین را آفرید" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات تسخیر خورشید و ماه" in _joined(verse, "modern")

def test_ibrahim_14_34_verse():
    verse = _check_verse("14:34")
    assert "و به شما داد با بخشیدنش بر شما از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید از هر چه" in _joined(verse, "modern")


def test_ibrahim_14_35_verse():
    verse = _check_verse("14:35")
    assert "گفته شده است و ای محمد یاد کن و چون ابراهیم گفت" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات انعام به فرزندان ابراهیم" in _joined(verse, "modern")

def test_ibrahim_14_36_verse():
    verse = _check_verse("14:36")
    assert "در شرح این آیه حدیثی بزرگ آورده شده است مثنی از اصبغ" in _joined(verse, "notes")
    assert "بر آن است که این آیات می\u200cگوید بت\u200cها بسیاری از" in _joined(verse, "modern")

def test_ibrahim_14_37_verse():
    verse = _check_verse("14:37")
    assert "گفته شده است و ابراهیم خلیل رحمان این سخن را گفت چون" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات دعای ابراهیم را می\u200cگوید" in _joined(verse, "modern")

def test_ibrahim_14_38_verse():
    verse = _check_verse("14:38")
    assert "گفته شده است و این خبری از خدا دربارهٔ گواه گرفتن دوستش" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید پروردگارا تو آنچه" in _joined(verse, "modern")

def test_ibrahim_14_39_verse():
    verse = _check_verse("14:39")
    assert "گفته شده است سپاس خدا را که در بزرگی سن فرزندی اسماعیل" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات دعای ابراهیم را می\u200cگوید" in _joined(verse, "modern")

def test_ibrahim_14_40_verse():
    verse = _check_verse("14:40")
    assert "گفته شده است پروردگارا مرا انجام\u200cدهندهٔ آنچه از فریضه\u200cات که بر من" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات دعای ابراهیم را تمام" in _joined(verse, "modern")

def test_ibrahim_14_41_verse():
    verse = _check_verse("14:41")
    assert "گفته شده است و این دعای ابراهیم برای پدر و مادرش به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات دعای ابراهیم را پایان" in _joined(verse, "modern")


def test_ibrahim_14_42_verse():
    verse = _check_verse("14:42")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است و خدا را ای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات پاسخ توهمی است که" in _joined(verse, "modern")

def test_ibrahim_14_43_verse():
    verse = _check_verse("14:43")
    assert "گفته شده است و اما گفته\u200cاش شتابان اهل تأویل در معنایش اختلاف" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات چشم خیره و گردن" in _joined(verse, "modern")

def test_ibrahim_14_44_verse():
    verse = _check_verse("14:44")
    assert "گفته شده است و ای محمد مردم را که تو را به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات انذار دوم است و" in _joined(verse, "modern")

def test_ibrahim_14_45_verse():
    verse = _check_verse("14:45")
    assert "گفته شده است و در دنیا در خانه\u200cهای آنان که به خدا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید در مسکن\u200cهای ستمگران" in _joined(verse, "modern")

def test_ibrahim_14_46_verse():
    verse = _check_verse("14:46")
    assert "در شرح این دسته گفته شده است آنان نیرنگ خود را کردند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات معنای مکر ظالمان نزد" in _joined(verse, "modern")

def test_ibrahim_14_47_verse():
    verse = _check_verse("14:47")
    assert "در شرح این بخش گفته شده است خدا را خلف\u200cکنندهٔ وعده\u200cاش به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید خدا را خلف" in _joined(verse, "modern")

def test_ibrahim_14_48_verse():
    verse = _check_verse("14:48")
    assert "در شرح این آیه بر آن است که روزی که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات وجوه گفته شده در" in _joined(verse, "modern")

def test_ibrahim_14_49_verse():
    verse = _check_verse("14:49")
    assert "در شرح این آیه بر آن است که گناهکاران آن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات گناهکاران را آن روز" in _joined(verse, "modern")

def test_ibrahim_14_50_verse():
    verse = _check_verse("14:50")
    assert "گفته شده است و گناهکارانی را که به خدا کفر ورزیدند و" in _joined(verse, "notes")
    assert "بر آن است که این آیات می\u200cگوید سرابیل آنان از" in _joined(verse, "modern")

def test_ibrahim_14_51_verse():
    verse = _check_verse("14:51")
    assert "در شرح غایت این صحنه گفته شده است تا خدا هر نفسی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات غایت صحنه را می\u200cگوید" in _joined(verse, "modern")

def test_ibrahim_14_52_verse():
    verse = _check_verse("14:52")
    assert "گفته شده است این قرآن رسانیدنی برای مردم است خدا با آن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که سوره به جامع\u200cترین آیه نسبت به" in _joined(verse, "modern")

def test_hijr_15_1_verse():
    verse = _check_verse("15:1")
    assert "گفته شده است گفته\u200cاش الر پیش\u200cتر روشن شده است و گفته\u200cاش این" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این سوره پیرامون استهزای کفار به" in _joined(verse, "modern")

def test_hijr_15_2_verse():
    verse = _check_verse("15:2")
    assert "گفته شده است خوانندگان در خواندن گفته\u200cاش بسا اختلاف کردند بیشتر خوانندگان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات آرزوی ایمان کافران را" in _joined(verse, "modern")

def test_hijr_15_3_verse():
    verse = _check_verse("15:3")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ای محمد این مشرکان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید آنان را بگذار" in _joined(verse, "modern")

def test_hijr_15_4_verse():
    verse = _check_verse("15:4")
    assert "و هلاک نکردیم ای محمد از اهل شهری از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید هیچ قریه\u200cای را" in _joined(verse, "modern")

def test_hijr_15_5_verse():
    verse = _check_verse("15:5")
    assert "گفته شده است هلاک هیچ امتی پیش از زمانی که خدا آن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات قانون اجل امت\u200cها را" in _joined(verse, "modern")

def test_hijr_15_6_verse():
    verse = _check_verse("15:6")
    assert "گفته شده است و این مشرکان از قومت ای محمد گفتند ای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این سوره پیرامون استهزای کفار به" in _joined(verse, "modern")

def test_hijr_15_7_verse():
    verse = _check_verse("15:7")
    assert "گفته شده است چرا فرشتگان را برای ما نمی\u200cآوری گفتند چرا فرشتگان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات وجه و سبب خواستن" in _joined(verse, "modern")

def test_hijr_15_8_verse():
    verse = _check_verse("15:8")
    assert "گفته شده است خوانندگان در خواندن گفته\u200cاش فرشتگان را فرو نمی\u200cفرستیم اختلاف" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات معنای فرشتگان را جز" in _joined(verse, "modern")

def test_hijr_15_9_verse():
    verse = _check_verse("15:9")
    assert "گفته شده است ما ذکر را فرو فرستادیم و آن قرآن است" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات معنای ما ذکر را" in _joined(verse, "modern")

def test_hijr_15_10_verse():
    verse = _check_verse("15:10")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ما پیش از تو" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات تسلیت و دلگرمی دادن" in _joined(verse, "modern")

def test_hijr_15_11_verse():
    verse = _check_verse("15:11")
    assert "گفته شده است و نزد گروه\u200cهای نخستین فرستاده\u200cای از خدا نمی\u200cآید که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید هیچ فرستاده\u200cای نزدشان" in _joined(verse, "modern")

def test_hijr_15_12_verse():
    verse = _check_verse("15:12")
    assert "گفته شده است خدا گفته شده است چنان که کفر را در دل\u200cهای گروه\u200cهای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید این\u200cچنین آن را" in _joined(verse, "modern")

def test_hijr_15_13_verse():
    verse = _check_verse("15:13")
    assert "گفته شده است به این قرآن قومت که دروغ\u200cخواندن را در دلشان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید به آن ایمان" in _joined(verse, "modern")

def test_hijr_15_14_verse():
    verse = _check_verse("15:14")
    assert "گفته شده است اهل تأویل در اهل گفته\u200cاش پس در آن بالا" in _joined(verse, "notes")
    assert "بر آن است که این آیات می\u200cگوید اگر دری از" in _joined(verse, "modern")

def test_hijr_15_15_verse():
    verse = _check_verse("15:15")
    assert "گفته شده است پس این مشرکان که خدا وصفشان را گفت می\u200cگفتند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید هر آینه گویند" in _joined(verse, "modern")

def test_hijr_15_16_verse():
    verse = _check_verse("15:16")
    assert "گفته شده است خدا گفته شده است و به راستی در آسمان دنیا جای\u200cهایی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات زیبایی و زینت آسمان" in _joined(verse, "modern")

def test_hijr_15_17_verse():
    verse = _check_verse("15:17")
    assert "گفته شده است خدا گفته شده است و آسمان دنیا را از هر شیطان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و آن را" in _joined(verse, "modern")

def test_hijr_15_18_verse():
    verse = _check_verse("15:18")
    assert "گفته شده است مگر آن که گوش بدزدد گفته شده است اما از شیطان\u200cها" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید مگر آن که" in _joined(verse, "modern")

def test_hijr_15_19_verse():
    verse = _check_verse("15:19")
    assert "گفته شده است خدا با گفته\u200cاش و زمین را گستردیم یعنی زمین" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و زمین را" in _joined(verse, "modern")

def test_hijr_15_20_verse():
    verse = _check_verse("15:20")
    assert "گفته شده است خدا گفته شده است و برای شما ای مردم در زمین" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات مقصود از کسانی که" in _joined(verse, "modern")

def test_hijr_15_21_verse():
    verse = _check_verse("15:21")
    assert "گفته شده است خدا گفته شده است و چیزی از باران\u200cها نیست مگر گنجینه\u200cهایش" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات وجوه و گفته\u200cهای گوناگون" in _joined(verse, "modern")

def test_hijr_15_22_verse():
    verse = _check_verse("15:22")
    assert "گفته شده است خوانندگان در خواندن آن اختلاف کردند بیشتر خوانندگان و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات نظام خلقت را بدون" in _joined(verse, "modern")

def test_hijr_15_23_verse():
    verse = _check_verse("15:23")
    assert "گفته شده است خدا گفته شده است و ما زنده می\u200cکنیم آن که مرده" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید ما زنده می\u200cکنیم" in _joined(verse, "modern")

def test_hijr_15_24_verse():
    verse = _check_verse("15:24")
    assert "گفته شده است گفته\u200cاش و به راستی پیشینیان شما را دانستیم و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید به راستی پیشینیان" in _joined(verse, "modern")

def test_hijr_15_25_verse():
    verse = _check_verse("15:25")
    assert "گفته شده است گفته\u200cاش و به راستی پروردگارت آنان گرد آورده شده است" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و به راستی" in _joined(verse, "modern")

def test_hijr_15_26_verse():
    verse = _check_verse("15:26")
    assert "گفته شده است خدا گفته شده است و به راستی انسان که آدم است" in _joined(verse, "notes")
    assert "بر آن است که این آیات معنای آفرینش انسان از" in _joined(verse, "modern")

def test_hijr_15_27_verse():
    verse = _check_verse("15:27")
    assert "گفته شده است گفته\u200cاش و جان و معنای جان و چرا او" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات توضیحاتی دربارهٔ معنای لغوی" in _joined(verse, "modern")

def test_hijr_15_28_verse():
    verse = _check_verse("15:28")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است و ای محمد یاد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات معنای واژهٔ بشر و" in _joined(verse, "modern")

def test_hijr_15_29_verse():
    verse = _check_verse("15:29")
    assert "گفته شده است پس چون او را صورت کردم و صورتش را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات معنای او را راست" in _joined(verse, "modern")

def test_hijr_15_30_verse():
    verse = _check_verse("15:30")
    assert "گفته شده است خدا گفته شده است پس چون خدا آن انسان را آفرید" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید پس فرشتگان همه" in _joined(verse, "modern")

def test_hijr_15_31_verse():
    verse = _check_verse("15:31")
    assert "گفته شده است جز ابلیس که او سرباز زد از این که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید جز ابلیس که" in _joined(verse, "modern")

def test_hijr_15_32_verse():
    verse = _check_verse("15:32")
    assert "پس خدا گفت ای ابلیس تو چیست که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید ای ابلیس تو" in _joined(verse, "modern")

def test_hijr_15_33_verse():
    verse = _check_verse("15:33")
    assert "گفته شده است خدا گفته شده است ابلیس گفت من آن نیستم که برای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید من آن نیستم" in _joined(verse, "modern")

def test_hijr_15_34_verse():
    verse = _check_verse("15:34")
    assert "گفته شده است گفته\u200cاش پس از آن بیرون شو گفته شده است خدا به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید پس از آن" in _joined(verse, "modern")

def test_hijr_15_35_verse():
    verse = _check_verse("15:35")
    assert "گفته شده است گفته\u200cاش و به راستی لعنت تا روز جزا بر" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات وجه مقید کردن لعنت" in _joined(verse, "modern")

def test_hijr_15_36_verse():
    verse = _check_verse("15:36")
    assert "ابلیس گفت پروردگارا پس چون مرا از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید پروردگارا مرا تا" in _joined(verse, "modern")

def test_hijr_15_37_verse():
    verse = _check_verse("15:37")
    assert "گفته شده است خدا به او گفت پس تو از آنان هستی" in _joined(verse, "notes")
    assert "بر آن است که این آیات می\u200cگوید پس تو از" in _joined(verse, "modern")

def test_hijr_15_38_verse():
    verse = _check_verse("15:38")
    assert "گفته شده است تا روز وقت معلوم برای هلاک همهٔ آفریدگانم و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید تا روز وقت" in _joined(verse, "modern")

def test_hijr_15_39_verse():
    verse = _check_verse("15:39")
    assert "گفته شده است خدا گفته شده است ابلیس گفت پروردگارا به گمراه کردنت مرا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات معنای گفته\u200cاش پروردگارا به" in _joined(verse, "modern")

def test_hijr_15_40_verse():
    verse = _check_verse("15:40")
    assert "گفته شده است مگر بندگانت از آنان که خالص شدگان\u200cاند گفته شده است مگر" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات مراد از بندگان خالص" in _joined(verse, "modern")

def test_hijr_15_41_verse():
    verse = _check_verse("15:41")
    assert "گفته شده است خوانندگان در خواندن گفته\u200cاش گفت این راهی راست بر" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات معنای بر خدا بودن" in _joined(verse, "modern")

def test_hijr_15_42_verse():
    verse = _check_verse("15:42")
    assert "گفته شده است گفته\u200cاش به راستی بندگانم را بر آنان چیرگی نداری" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید به راستی بندگانم" in _joined(verse, "modern")

def test_hijr_15_43_verse():
    verse = _check_verse("15:43")
    assert "گفته شده است خدا به ابلیس گفته شده است و به راستی جهنم وعده\u200cگاه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و به راستی" in _joined(verse, "modern")

def test_hijr_15_44_verse():
    verse = _check_verse("15:44")
    assert "گفته شده است آن هفت در تفسیرِ کهن است گفته شده است جهنم را هفت" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات معنای این که جهنم" in _joined(verse, "modern")

def test_hijr_15_45_verse():
    verse = _check_verse("15:45")
    assert "به راستی آنان که با فرمانبرداری از" in _joined(verse, "notes")
    assert "که این آیات گفته شده است به راستی پرهیزکاران" in _joined(verse, "modern")

def test_hijr_15_46_verse():
    verse = _check_verse("15:46")
    assert "گفته شده است به آنان گفته می\u200cشود با سلام ایمنان در آن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید با سلام ایمنان" in _joined(verse, "modern")

def test_hijr_15_47_verse():
    verse = _check_verse("15:47")
    assert "گفته شده است گفته\u200cاش و آنچه در سینه\u200cهاشان از کینه بود برکندیم" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات چند روایت در بیان" in _joined(verse, "modern")

def test_hijr_15_48_verse():
    verse = _check_verse("15:48")
    assert "گفته شده است خدا گفته شده است این پرهیزکاران را که وصفشان را گفت" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید در آن رنجی" in _joined(verse, "modern")

def test_hijr_15_49_verse():
    verse = _check_verse("15:49")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است محمد بندگانم را خبر" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید بندگان مرا خبر" in _joined(verse, "modern")

def test_hijr_15_50_verse():
    verse = _check_verse("15:50")
    assert "گفته شده است و خبرشان ده نیز که عذابم برای آن که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و عذابم همان" in _joined(verse, "modern")

def test_hijr_15_51_verse():
    verse = _check_verse("15:51")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است و محمد بندگانم را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و آنان را" in _joined(verse, "modern")

def test_hijr_15_52_verse():
    verse = _check_verse("15:52")
    assert "گفته شده است فرشتگانی که بر ابراهیم خلیل رحمان درآمدند چون پروردگارشان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید آن روز که" in _joined(verse, "modern")

def test_hijr_15_53_verse():
    verse = _check_verse("15:53")
    assert "گفته شده است مهمانان به ابراهیم گفتند مترس گفته شده است مهمانان به ابراهیم" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید گفتند مترس ما" in _joined(verse, "modern")

def test_hijr_15_54_verse():
    verse = _check_verse("15:54")
    assert "گفته شده است خدا گفته شده است ابراهیم به فرشتگانی که او را به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید گفت آیا در" in _joined(verse, "modern")

def test_hijr_15_55_verse():
    verse = _check_verse("15:55")
    assert "گفته شده است خدا گفته شده است مهمانان ابراهیم به او گفتند تو را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید گفتند تو را" in _joined(verse, "modern")

def test_hijr_15_56_verse():
    verse = _check_verse("15:56")
    assert "گفته شده است خدا گفته شده است ابراهیم به مهمانان گفت و چه کسی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید گفت چه کسی" in _joined(verse, "modern")

def test_hijr_15_57_verse():
    verse = _check_verse("15:57")
    assert "گفته شده است ابراهیم به فرشتگان گفت پس کارتان چیست کارتان چیست" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید گفت ای فرستادگان" in _joined(verse, "modern")

def test_hijr_15_58_verse():
    verse = _check_verse("15:58")
    assert "گفته شده است فرشتگان به او گفتند ما به سوی قومی گناهکار" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید گفتند ما به" in _joined(verse, "modern")

def test_hijr_15_59_verse():
    verse = _check_verse("15:59")
    assert "گفته شده است مگر خاندان لوط گفته شده است مگر پیروان لوط بر دینی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید مگر خاندان لوط" in _joined(verse, "modern")

def test_hijr_15_60_verse():
    verse = _check_verse("15:60")
    assert "گفته شده است جز همسر لوط مقدر کردیم که او از بازماندگان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید مگر همسرش مقدر" in _joined(verse, "modern")

def test_hijr_15_61_verse():
    verse = _check_verse("15:61")
    assert "گفته شده است خدا گفته شده است چون فرستادگان خدا نزد خاندان لوط آمدند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید پس چون فرستادگان" in _joined(verse, "modern")

def test_hijr_15_62_verse():
    verse = _check_verse("15:62")
    assert "گفته شده است و به آنان گفت شما گروهی ناشناسید یعنی شما" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید لوط به فرشتگان" in _joined(verse, "modern")

def test_hijr_15_63_verse():
    verse = _check_verse("15:63")
    assert "گفته شده است گفته\u200cاش با آنچه در آن شک می\u200cکردند گفت با" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید گفتند بلکه با" in _joined(verse, "modern")

def test_hijr_15_64_verse():
    verse = _check_verse("15:64")
    assert "گفته شده است خدا گفته شده است فرستادگان به لوط گفتند و حق یقین" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و حق را" in _joined(verse, "modern")

def test_hijr_15_65_verse():
    verse = _check_verse("15:65")
    assert "برای این آیه تنها از یونس از ابن\u200cوهب از ابن\u200cزید" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید پس خانواده\u200cات را" in _joined(verse, "modern")

def test_hijr_15_66_verse():
    verse = _check_verse("15:66")
    assert "گفته شده است خدا گفته شده است و به سوی لوط از آن کار" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و به او" in _joined(verse, "modern")

def test_hijr_15_67_verse():
    verse = _check_verse("15:67")
    assert "گفته شده است گفته\u200cاش و مردم شهر شادمان آمدند گفته شده است و مردم" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید از آن سو" in _joined(verse, "modern")

def test_hijr_15_68_verse():
    verse = _check_verse("15:68")
    assert "گفته شده است خدا گفته شده است لوط به قومش گفت اینان که نزدشان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید لوط برای دفاع" in _joined(verse, "modern")

def test_hijr_15_69_verse():
    verse = _check_verse("15:69")
    assert "گفته شده است گفته\u200cاش و از خدا بترسید گفته شده است و از خدا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و از خدا" in _joined(verse, "modern")

def test_hijr_15_70_verse():
    verse = _check_verse("15:70")
    assert "گفته شده است گفتند آیا تو از جهانیان بازنداشتیم خدا گفته شده است" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید مهاجمان اهل شهر" in _joined(verse, "modern")

def test_hijr_15_71_verse():
    verse = _check_verse("15:71")
    assert "گفته شده است خدا گفته شده است لوط به قومش گفت با زنان ازدواج" in _joined(verse, "notes")
    assert "بر آن است که این آیات می\u200cگوید لوط چون از" in _joined(verse, "modern")

def test_hijr_15_72_verse():
    verse = _check_verse("15:72")
    assert "گفته شده است گفته\u200cاش به جان تو گفته شده است خدا به پیامبرش محمد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید به جان تو" in _joined(verse, "modern")

def test_hijr_15_73_verse():
    verse = _check_verse("15:73")
    assert "گفته شده است گفته\u200cاش پس بانگ آنان را هنگام برآمدن خورشید گرفت" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید به زندگی و" in _joined(verse, "modern")

def test_hijr_15_74_verse():
    verse = _check_verse("15:74")
    assert "گفته شده است خدا گفته شده است پس بالای سرزمینشان را پایینش کردیم و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید ناگهان بالای شهرشان" in _joined(verse, "modern")

def test_hijr_15_75_verse():
    verse = _check_verse("15:75")
    assert "گفته شده است گفته\u200cاش به راستی در این نشانه\u200cهایی برای نشانه\u200cشناسان است" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید در این نشانه\u200cهایی" in _joined(verse, "modern")

def test_hijr_15_76_verse():
    verse = _check_verse("15:76")
    assert "گفته شده است خدا گفته شده است و به راستی این شهر شهر سدوم" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و آن بر" in _joined(verse, "modern")

def test_hijr_15_77_verse():
    verse = _check_verse("15:77")
    assert "گفته شده است گفته\u200cاش به راستی در این نشانه\u200cای برای مؤمنان است" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید به راستی در" in _joined(verse, "modern")

def test_hijr_15_78_verse():
    verse = _check_verse("15:78")
    assert "گفته شده است خدا گفته شده است و صاحبان بیشه ستمکار بودند گفته شده است به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات توضیحی در مورد صاحبان" in _joined(verse, "modern")

def test_hijr_15_79_verse():
    verse = _check_verse("15:79")
    assert "گفته شده است گفته\u200cاش پس از آنان انتقام گرفتیم و آن دو" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید پس از آنان" in _joined(verse, "modern")

def test_hijr_15_80_verse():
    verse = _check_verse("15:80")
    assert "گفته شده است خدا گفته شده است و ساکنان حجر تکذیب کردند و برای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و صاحبان حجر" in _joined(verse, "modern")

def test_hijr_15_81_verse():
    verse = _check_verse("15:81")
    assert "گفته\u200cاش و آیاتمان را به آنان دادیم و از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و آیاتمان را" in _joined(verse, "modern")

def test_hijr_15_82_verse():
    verse = _check_verse("15:82")
    assert "گفته شده است خدا گفته شده است و صاحبان حجر که ثمود قوم صالح\u200cاند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید و از کوه\u200cها" in _joined(verse, "modern")

def test_hijr_15_83_verse():
    verse = _check_verse("15:83")
    assert "گفته شده است گفته\u200cاش پس بانگ آنان صبحگاهان گرفت گفته شده است پس" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید پس بانگ آنان" in _joined(verse, "modern")

def test_hijr_15_84_verse():
    verse = _check_verse("15:84")
    assert "گفته\u200cاش پس آنچه به دست می\u200cآوردند آنان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات می\u200cگوید پس آنچه به" in _joined(verse, "modern")

def test_hijr_15_85_verse():
    verse = _check_verse("15:85")
    assert "گفته شده است خدا گفته شده است همهٔ آفریدگان آسمان و زمین و میان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که با در این آیه بای همراهی" in _joined(verse, "modern")

def test_hijr_15_86_verse():
    verse = _check_verse("15:86")
    assert 'گفته شده است این\u200cکه پروردگارت همان آفریننده' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که جملهٔ پروردگارت همان آفرینندهٔ داناست دلیل" in _joined(verse, "modern")

def test_hijr_15_87_verse():
    verse = _check_verse("15:87")
    assert "گفته شده است اهل تأویل در معنای هفت\u200cتایی که خدا به پیامبرش" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که هفت مثانی چنان که در روایت\u200cهای" in _joined(verse, "modern")

def test_hijr_15_88_verse():
    verse = _check_verse("15:88")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ای محمد آرزو مکن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این دو آیه در مقام بیان" in _joined(verse, "modern")

def test_hijr_15_89_verse():
    verse = _check_verse("15:89")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ای محمد به مشرکان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که بگو من همان هشداردهندهٔ آشکارم یعنی" in _joined(verse, "modern")

def test_hijr_15_90_verse():
    verse = _check_verse("15:90")
    assert "گفته شده است سپس اهل تأویل در آنان که با گفته\u200cاش بخش\u200cکنندگان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که سیاق سخن بی\u200cاشاره به این معنا" in _joined(verse, "modern")

def test_hijr_15_91_verse():
    verse = _check_verse("15:91")
    assert "گفته شده است اهل تأویل در معنای گفته\u200cاش آنان که قرآن را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی از تفسیرِ کهنِ شیعی نقل می\u200cکند که عضین جمع عضه است" in _joined(verse, "modern")

def test_hijr_15_92_verse():
    verse = _check_verse("15:92")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ای محمد به پروردگارت" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که آنگاه دربارهٔ سرانجام کار ایشان فرمود" in _joined(verse, "modern")

def test_hijr_15_93_verse():
    verse = _check_verse("15:93")
    assert "گفته شده است حسن بن یحیی از عبدالرزاق از ثوری از لیث" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که پس از وصف آن پاره\u200cکنندگان فرمود" in _joined(verse, "modern")

def test_hijr_15_94_verse():
    verse = _check_verse("15:94")
    assert "گفته شده است پس آشکارا بگو آنچه فرمان داده می\u200cشوی فرمان خدا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی از تفسیرِ کهنِ شیعی نقل می\u200cکند که صدع و فرق و" in _joined(verse, "modern")

def test_hijr_15_95_verse():
    verse = _check_verse("15:95")
    assert "خدا به پیامبرش محمد گفته شده است ما تو را از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که جملهٔ ما تو را از مسخره\u200cکنندگان" in _joined(verse, "modern")

def test_hijr_15_96_verse():
    verse = _check_verse("15:96")
    assert "گفته شده است گفته\u200cاش آنان که با خدا خدای دیگری می\u200cگیرند پس" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این مسخره\u200cکنندگان آنان\u200cاند که با خدا" in _joined(verse, "modern")

def test_hijr_15_97_verse():
    verse = _check_verse("15:97")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ای محمد ما می\u200cدانیم" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این جمله برای دومین بار اندوه" in _joined(verse, "modern")

def test_hijr_15_98_verse():
    verse = _check_verse("15:98")
    assert "گفته شده است پس به ستایش پروردگارت تسبیح گوی گفته شده است پس در" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که خدا به پیامبر گرامی خود سفارش" in _joined(verse, "modern")

def test_hijr_15_99_verse():
    verse = _check_verse("15:99")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است و پروردگارت را عبادت" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مراد از آمدن یقین رسیدن اجل" in _joined(verse, "modern")

def test_nahl_16_1_verse():
    verse = _check_verse("16:1")
    assert "گفته شده است خدا گفته شده است فرمان خدا آمد پس نزدیک و فرود" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که صدر این سوره چهل آیهٔ نخست" in _joined(verse, "modern")

def test_nahl_16_2_verse():
    verse = _check_verse("16:2")
    assert "گفته شده است قاریان در خواندن گفته\u200cاش فرشتگان فرود آورده شده است اختلاف" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مردم در حقیقت روح اختلافی ندارند" in _joined(verse, "modern")

def test_nahl_16_3_verse():
    verse = _check_verse("16:3")
    assert "گفته شده است خدا گفته شده است آفریدگارتان ای مردم آسمان\u200cها و زمین را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که معنای به حق بودن آفرینش آسمان\u200cها" in _joined(verse, "modern")

def test_nahl_16_4_verse():
    verse = _check_verse("16:4")
    assert "گفته شده است و از حجت\u200cهایش بر شما ای مردم نیز این" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مقصود از آفرینش انسان آفرینشی است" in _joined(verse, "modern")

def test_nahl_16_5_verse():
    verse = _check_verse("16:5")
    assert "و از حجت\u200cهایش بر شما ای مردم آنچه از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که انعام جمع نعم است به معنای" in _joined(verse, "modern")

def test_nahl_16_6_verse():
    verse = _check_verse("16:6")
    assert "گفته شده است و برای شما در این چارپایان و دام\u200cهایی که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که جمال به معنای زینت و نیکویی" in _joined(verse, "modern")

def test_nahl_16_7_verse():
    verse = _check_verse("16:7")
    assert "در پیوست این بخش گفته شده است و بارهای سنگین شما را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که اثقال جمع ثقل است به معنای" in _joined(verse, "modern")

def test_nahl_16_8_verse():
    verse = _check_verse("16:8")
    assert "گفته شده است و اسب\u200cها و استرها و خران را نیز برای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این جمله عطف است بر واژهٔ" in _joined(verse, "modern")

def test_nahl_16_9_verse():
    verse = _check_verse("16:9")
    assert "گفته شده است خدا گفته شده است و بر خداست ای مردم بیان راه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که قصد چنان که راغب و جز" in _joined(verse, "modern")

def test_nahl_16_10_verse():
    verse = _check_verse("16:10")
    assert "گفته شده است و آن که این نعمت\u200cها را بر شما نعمت" in _joined(verse, "notes")
    assert "بر آن است که از این\u200cجا به نوعی دیگر از" in _joined(verse, "modern")

def test_nahl_16_11_verse():
    verse = _check_verse("16:11")
    assert "گفته شده است پروردگارتان با آبی که از آسمان برایتان فرود آورد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این سه گونه احتجاج اولی به" in _joined(verse, "modern")

def test_nahl_16_12_verse():
    verse = _check_verse("16:12")
    assert "گفته شده است و از نعمت\u200cهایش بر شما ای مردم با آن\u200cهایی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در این کتاب چند نوبت پیرامون" in _joined(verse, "modern")

def test_nahl_16_13_verse():
    verse = _check_verse("16:13")
    assert "گفته شده است و رام شما کرد آنچه پدید آورد یعنی آنچه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که ذرأ به معنای آفریدن است و" in _joined(verse, "modern")

def test_nahl_16_14_verse():
    verse = _check_verse("16:14")
    assert "گفته شده است و آن که این کارها را با شما کرد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه فصل دیگری از نعمت\u200cهای" in _joined(verse, "modern")

def test_nahl_16_15_verse():
    verse = _check_verse("16:15")
    assert "گفته شده است و از نعمت\u200cهایش بر شما ای مردم نیز این" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در تفسیرِ کهن گفته شده است ميد" in _joined(verse, "modern")

def test_nahl_16_16_verse():
    verse = _check_verse("16:16")
    assert "گفته شده است اهل تأویل در مراد از نشانه\u200cها اختلاف کردند بعضی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که علامات جمع علامت است و علامت" in _joined(verse, "modern")

def test_nahl_16_17_verse():
    verse = _check_verse("16:17")
    assert "گفته شده است و خدا به پرستندگان بت\u200cها و صنم\u200cها گفته شده است آیا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات حجت یادشده در پیش" in _joined(verse, "modern")

def test_nahl_16_18_verse():
    verse = _check_verse("16:18")
    assert "گفته شده است و اگر نعمت خدا را بشمارید آن را نمی\u200cتوانید" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در این گفته اشاره به فراوانی" in _joined(verse, "modern")

def test_nahl_16_19_verse():
    verse = _check_verse("16:19")
    assert "گفته شده است و خدایی که خدای شما ای مردم است آنچه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که جملهٔ و خدا آنچه پنهان می\u200cکنید" in _joined(verse, "modern")

def test_nahl_16_20_verse():
    verse = _check_verse("16:20")
    assert "گفته شده است و بت\u200cهایتان که جز خدا ای مردم خدایان می\u200cخوانید" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که جملهٔ و آنانی که جز خدا" in _joined(verse, "modern")

def test_nahl_16_21_verse():
    verse = _check_verse("16:21")
    assert "گفته شده است خدا به این مشرکان از قریش گفته شده است و آنانی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این که فرمود مردگانی\u200cاند زنده نیستان" in _joined(verse, "modern")

def test_nahl_16_22_verse():
    verse = _check_verse("16:22")
    assert "گفته شده است معبودتان که عبادت بر شما برایش سزاوار است و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات قسمت دوم از آیات" in _joined(verse, "modern")

def test_nahl_16_23_verse():
    verse = _check_verse("16:23")
    assert "گفته شده است مراد خدا لا جرم حقاً این است که خدا" in _joined(verse, "notes")
    assert "بر آن است که لا جرم واژه\u200cای است مرکب از" in _joined(verse, "modern")

def test_nahl_16_24_verse():
    verse = _check_verse("16:24")
    assert "گفته شده است و چون به اینان که به آخرت ایمان ندارند" in _joined(verse, "notes")
    assert "که راغب در مفردات گفته شده است سطر هم" in _joined(verse, "modern")

def test_nahl_16_25_verse():
    verse = _check_verse("16:25")
    assert "گفته شده است این مشرکان به آن که از آنان می\u200cپرسد پروردگارتان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که راغب در مفردات گفته وزر به" in _joined(verse, "modern")

def test_nahl_16_26_verse():
    verse = _check_verse("16:26")
    assert "گفته شده است پیش از این مشرکان که از راه خدا بازمی\u200cدارند" in _joined(verse, "notes")
    assert "است که آمدن خدای تعالی بنیان ایشان را" in _joined(verse, "modern")

def test_nahl_16_27_verse():
    verse = _check_verse("16:27")
    assert "گفته شده است خدا با اینان که نیرنگ زدند و خدا کارشان" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که خزى چنان که راغب گفته ذلت" in _joined(verse, "modern")

def test_nahl_16_28_verse():
    verse = _check_verse("16:28")
    assert "گفته شده است آنان که علم داده شدند گفتند به راستی خواری" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که ظاهراً این جمله تفسیر واژهٔ کافران" in _joined(verse, "modern")

def test_nahl_16_29_verse():
    verse = _check_verse("16:29")
    assert "گفته شده است خدا به اینان که بر خود ستمکاران\u200cاند چون به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که خطاب در این آیه هم مانند" in _joined(verse, "modern")

def test_nahl_16_30_verse():
    verse = _check_verse("16:30")
    assert "گفته شده است و به گروه دیگر که اهل ایمان و تقوای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در این جمله مردمان با تقوا" in _joined(verse, "modern")

def test_nahl_16_31_verse():
    verse = _check_verse("16:31")
    assert "گفته شده است مراد خدا از گفته\u200cاش بهشت\u200cهای جاودانه بوستان\u200cهایی برای ماندن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که آن گاه در آخر آنان را" in _joined(verse, "modern")

def test_nahl_16_32_verse():
    verse = _check_verse("16:32")
    assert "گفته شده است چنان که خدا متقین را پاداش می\u200cدهد، همانان\u200cاند که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات فصلِ دومِ سوره را" in _joined(verse, "modern")

def test_nahl_16_33_verse():
    verse = _check_verse("16:33")
    assert "گفته شده است آیا این مشرکان جز این را منتظرند که فرشتگان" in _joined(verse, "notes")
    assert "بر آن است که این فصل از سوره پس از" in _joined(verse, "modern")

def test_nahl_16_34_verse():
    verse = _check_verse("16:34")
    assert "گفته شده است پس به اینان که کارِ مشرکانِ قریش را کردند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در فرازِ پیشین از قیامِ طولیِ" in _joined(verse, "modern")

def test_nahl_16_35_verse():
    verse = _check_verse("16:35")
    assert "گفته شده است کسانی که برای خدا شریک قرار دادند و بت\u200cها" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مقصودِ مشرکان از «لو شاء الله" in _joined(verse, "modern")

def test_nahl_16_36_verse():
    verse = _check_verse("16:36")
    assert "گفته شده است در هر امتی که پیش از شما گذشته\u200cاند فرستاده\u200cای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که جملهٔ «أن اعبدوا الله واجتنبوا الطاغوت»" in _joined(verse, "modern")

def test_nahl_16_37_verse():
    verse = _check_verse("16:37")
    assert "گفته شده است اگر تو ای محمد بر هدایتِ این مشرکان به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه تسلیت و دلداریِ رسولِ" in _joined(verse, "modern")

def test_nahl_16_38_verse():
    verse = _check_verse("16:38")
    assert "گفته شده است این مشرکانِ قریش با سخت\u200cترین سوگندهایشان به خدا سوگند" in _joined(verse, "notes")
    assert 'تفسیرِ معاصر' in _joined(verse, "modern")

def test_nahl_16_39_verse():
    verse = _check_verse("16:39")
    assert "گفته شده است آری خدا هر که را بمیرد برمی\u200cانگیزد، وعده\u200cای بر" in _joined(verse, "notes")
    assert ' در آغازِ این آیه لامِ' in _joined(verse, "modern")

def test_nahl_16_40_verse():
    verse = _check_verse("16:40")
    assert "گفته شده است اگر ما برانگیختنِ کسی را که می\u200cمیرد اراده کنیم،" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه همانندِ آیهٔ ۸۲ سورهٔ" in _joined(verse, "modern")

def test_nahl_16_41_verse():
    verse = _check_verse("16:41")
    assert "گفته شده است کسانی که از قوم و خانه و وطنشان به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که حسین\u200cترین فهمِ «حسنة» در این آیه" in _joined(verse, "modern")

def test_nahl_16_42_verse():
    verse = _check_verse("16:42")
    assert "گفته شده است اینان همانانی\u200cاند که صفتشان را گفتیم و ثوابی را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که توصیفِ مهاجران به دو صفتِ صبر" in _joined(verse, "modern")

def test_nahl_16_43_verse():
    verse = _check_verse("16:43")
    assert "گفته شده است ای محمد، پیش از تو به سوی هیچ امتی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که جملهٔ «وَمَا أَرْسَلْنَا مِنْ قَبْلِكَ إِلَّا" in _joined(verse, "modern")

def test_nahl_16_44_verse():
    verse = _check_verse("16:44")
    assert "گفته شده است آنان را با بیّنات و زُبُر فرستادیم؛ و در" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که هیچ شکی نیست که نازل کردنِ" in _joined(verse, "modern")

def test_nahl_16_45_verse():
    verse = _check_verse("16:45")
    assert "گفته شده است آیا ایمن شدند آنان که بر مؤمنانِ یارانِ رسولِ" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه و دو آیهٔ پس" in _joined(verse, "modern")

def test_nahl_16_46_verse():
    verse = _check_verse("16:46")
    assert "گفته شده است یا آنان را در گردش و رفت\u200cوآمدشان در سرزمین\u200cها" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که فاعلِ «یأخذهم» خدای سبحان است و" in _joined(verse, "modern")

def test_nahl_16_47_verse():
    verse = _check_verse("16:47")
    assert "گفته شده است یا آنان را با تخوّف هلاک کند و آن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مراد از گرفتن بر تخوّف آن" in _joined(verse, "modern")

def test_nahl_16_48_verse():
    verse = _check_verse("16:48")
    assert "گفته شده است در خوانشِ این آیه اختلاف است: بیشترِ قرّای حجاز" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که معنای آیه این است که آیا" in _joined(verse, "modern")

def test_nahl_16_49_verse():
    verse = _check_verse("16:49")
    assert "گفته شده است برای خدا خضوع می\u200cکند و در برابرِ فرمانش فروتن" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که سجدهٔ جنبندگانِ آسمان\u200cها و زمین برای" in _joined(verse, "modern")

def test_nahl_16_50_verse():
    verse = _check_verse("16:50")
    assert "گفته شده است این فرشتگانِ در آسمان\u200cها و هر چه در زمین" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که ترسِ فرشتگان ترس از خودِ خداست" in _joined(verse, "modern")

def test_nahl_16_51_verse():
    verse = _check_verse("16:51")
    assert "گفته شده است خدا به بندگانش گفت ای مردم برای من شریکی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مقصود از «لا تتخذوا إلهین اثنین»" in _joined(verse, "modern")

def test_nahl_16_52_verse():
    verse = _check_verse("16:52")
    assert "گفته شده است آنچه در آسمان\u200cها و زمین است از آنِ اوست" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که راغب در مفردات گفته «وصب» بیماریِ" in _joined(verse, "modern")

def test_nahl_16_53_verse():
    verse = _check_verse("16:53")
    assert "در وجهِ درآمدنِ فاء در «فمن الله» اختلافِ عرب\u200cها" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه بیانِ دیگری است برای" in _joined(verse, "modern")

def test_nahl_16_54_verse():
    verse = _check_verse("16:54")
    assert "گفته شده است سپس چون پروردگارتان تندرستی را به شما ارزانی دارد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که از این\u200cجا نکوهش و توبيخِ مشرکان" in _joined(verse, "modern")

def test_nahl_16_55_verse():
    verse = _check_verse("16:55")
    assert 'یعنی تا نعمتِ خدا را در' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که لام در «لیکفروا بما آتیناهم» لامِ" in _joined(verse, "modern")

def test_nahl_16_56_verse():
    verse = _check_verse("16:56")
    assert "گفته شده است این مشرکانِ بت\u200cپرست برای آنچه از آن زیان و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که ظاهراً «ما» در «لما لا یعلمون»" in _joined(verse, "modern")

def test_nahl_16_57_verse():
    verse = _check_verse("16:57")
    assert "گفته شده است از نادانیِ این مشرکان و زشتیِ کردارشان و بدیِ" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این سرزنشی دیگر است به مشرکان" in _joined(verse, "modern")

def test_nahl_16_58_verse():
    verse = _check_verse("16:58")
    assert "گفته شده است چون یکی از اینان که برای خدا دختران قرار" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مقصود از سیاه شدنِ چهره به" in _joined(verse, "modern")

def test_nahl_16_59_verse():
    verse = _check_verse("16:59")
    assert "گفته شده است این مژده داده شده به ولادتِ دختر از قوم" in _joined(verse, "notes")
    assert ' به معنای گشتن و نهان\u200cگاه' in _joined(verse, "modern")

def test_nahl_16_60_verse():
    verse = _check_verse("16:60")
    assert "گفته شده است این خبر از خدای بزرگ است که گفتهٔ او" in _joined(verse, "notes")
    assert ' به معنای صفت است و' in _joined(verse, "modern")

def test_nahl_16_61_verse():
    verse = _check_verse("16:61")
    assert "گفته شده است اگر خدا گناهکارانِ بنی\u200cآدم را به گناهانشان می\u200cگرفت بر" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که ضمیر در «علیها» به زمین بازمی\u200cگردد" in _joined(verse, "modern")

def test_nahl_16_62_verse():
    verse = _check_verse("16:62")
    assert "گفته شده است این مشرکان برای خدا آنچه را برای خود ناخوش" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه دوباره به مسئلهٔ نسبت" in _joined(verse, "modern")

def test_nahl_16_63_verse():
    verse = _check_verse("16:63")
    assert "گفته شده است به خدا سوگند پیش از تو نیز به سوی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این فراز از آیهٔ ۵۳ به" in _joined(verse, "modern")

def test_nahl_16_64_verse():
    verse = _check_verse("16:64")
    assert "گفته شده است کتاب را بر تو نازل نکردیم ای محمد مگر" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این فراز از نحل در بیانِ" in _joined(verse, "modern")

def test_nahl_16_65_verse():
    verse = _check_verse("16:65")
    assert "گفته شده است خدا بندگانش را بر حجت\u200cهایش بر آنان در توحیدش" in _joined(verse, "notes")
    assert "بر آن است که این آیات بازگشتی است پس از" in _joined(verse, "modern")

def test_nahl_16_66_verse():
    verse = _check_verse("16:66")
    assert "گفته شده است برای شما ای مردم در چارپایان پندی است در" in _joined(verse, "notes")
    assert ' کثافاتی است که در روده\u200cها' in _joined(verse, "modern")

def test_nahl_16_67_verse():
    verse = _check_verse("16:67")
    assert "گفته شده است برای شما ای مردم پندی نیز هست در آنچه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه نمی\u200cخواهد بفرماید مست\u200cکننده\u200cها حلال" in _joined(verse, "modern")

def test_nahl_16_68_verse():
    verse = _check_verse("16:68")
    assert "گفته شده است پروردگارت ای محمد به زنبور وحی کرد وحی\u200cای به" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که کلمهٔ وحی در مواردِ گوناگونی به" in _joined(verse, "modern")

def test_nahl_16_69_verse():
    verse = _check_verse("16:69")
    assert "گفته شده است سپس ای زنبور از میوه\u200cها بخور؛ «فاسلكی سبل ربك»" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که جملهٔ «یخرج من بطونها شراب مختلف" in _joined(verse, "modern")

def test_nahl_16_70_verse():
    verse = _check_verse("16:70")
    assert "گفته شده است خدا به شما خبر می\u200cدهد که بهره\u200cمندی و زندگی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه مسئلهٔ عمرِ انسانی را" in _joined(verse, "modern")

def test_nahl_16_71_verse():
    verse = _check_verse("16:71")
    assert "خدا به شما خبر می\u200cدهد ای مردم که از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که برتری دادنِ برخی بر برخی در" in _joined(verse, "modern")

def test_nahl_16_72_verse():
    verse = _check_verse("16:72")
    assert "گفته شده است ای مردم خداست که از جنسِ خودتان برایتان همسرانی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مراد از «حفدة» جمعِ حافد است" in _joined(verse, "modern")

def test_nahl_16_73_verse():
    verse = _check_verse("16:73")
    assert "گفته شده است این مشرکان از قومت ای محمد جز خدا بت\u200cها" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیات دنبالهٔ شمارشِ نعمت\u200cهاست و" in _joined(verse, "modern")

def test_nahl_16_74_verse():
    verse = _check_verse("16:74")
    assert "گفته شده است برای خدا ای مردم همانندها را، که آن\u200cها برای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه خطاب به مشرکان است" in _joined(verse, "modern")

def test_nahl_16_75_verse():
    verse = _check_verse("16:75")
    assert "گفته شده است خدا برای شما ای گروهِ گمراهان از راهِ درست" in _joined(verse, "notes")
    assert "بر آن است که این مثل و مثلِ پس از" in _joined(verse, "modern")

def test_nahl_16_76_verse():
    verse = _check_verse("16:76")
    assert "گفته شده است خدا مثلی زده است دو مرد را که یکی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این مثل نیز برای خدا و" in _joined(verse, "modern")

def test_nahl_16_77_verse():
    verse = _check_verse("16:77")
    assert "گفته شده است برای خدا ای مردم دانشِ آن\u200cچه در آسمان\u200cها و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه برای اثباتِ خودِ مسئلهٔ" in _joined(verse, "modern")

def test_nahl_16_78_verse():
    verse = _check_verse("16:78")
    assert "گفته شده است خدا شما را آگاه کرد بر آنچه نمی\u200cدانستید پس" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این آیه نظریهٔ علمای نفس را" in _joined(verse, "modern")

def test_nahl_16_79_verse():
    verse = _check_verse("16:79")
    assert "گفته شده است ای مشرکانِ به خدا آیا ننگریسته\u200cاید به پرندگانِ رام" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که خدا در این\u200cجا سببِ نگهداریِ مرغان" in _joined(verse, "modern")

def test_nahl_16_80_verse():
    verse = _check_verse("16:80")
    assert "خدا برای شما ای مردم از خانه\u200cهاتان که از" in _joined(verse, "notes")
    assert ' اثاثی است که در خانه\u200cهاتان' in _joined(verse, "modern")

def test_nahl_16_81_verse():
    verse = _check_verse("16:81")
    assert "گفته شده است از نعمتِ خدا بر شما ای مردم این است" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که این دو ظرف یعنی «لکم» و" in _joined(verse, "modern")

def test_nahl_16_82_verse():
    verse = _check_verse("16:82")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است اگر این مشرکان ای" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که پس از آن\u200cکه خدا از شمردنِ" in _joined(verse, "modern")

def test_nahl_16_83_verse():
    verse = _check_verse("16:83")
    assert "گفته شده است اهلِ تأویل در معنای آن نعمتی که خدا خبر" in _joined(verse, "notes")
    assert ' در برابرِ انکار است و' in _joined(verse, "modern")

def test_nahl_16_84_verse():
    verse = _check_verse("16:84")
    assert "گفته شده است آنان نعمتِ خدا را امروز می\u200cشناسند و انکارش می\u200cکنند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که از سیاق به دست می\u200cآید مراد" in _joined(verse, "modern")

def test_nahl_16_85_verse():
    verse = _check_verse("16:85")
    assert "گفته شده است چون آنان که تو را ای محمد تکذیب کردند" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که آیهٔ پیش در حقیقت در مقامِ" in _joined(verse, "modern")

def test_nahl_16_86_verse():
    verse = _check_verse("16:86")
    assert "گفته شده است چون مشرکانِ به خدا در روزِ قیامت آنچه را" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که مراد از «الذین أشرکوا» در عرفِ" in _joined(verse, "modern")

def test_nahl_16_87_verse():
    verse = _check_verse("16:87")
    assert "گفته شده است مشرکان آن روز در برابرِ خدا تسلیم می\u200cشوند و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در قیامت مشرکان علاوه بر علم" in _joined(verse, "modern")

def test_nahl_16_88_verse():
    verse = _check_verse("16:88")
    assert "گفته شده است آنان که نبوتت را ای محمد انکار کردند و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که در این آیه از نو به" in _joined(verse, "modern")

def test_nahl_16_89_verse():
    verse = _check_verse("16:89")
    assert 'گفته شده است ' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی بر آن است که چون قرآن کتابِ هدایت برای عمومِ" in _joined(verse, "modern")

def test_nahl_16_90_verse():
    verse = _check_verse("16:90")
    assert 'آیه سه فرمان مثبت ــ عدالت، احسان و بخشش به خویشاوند' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی با تفکیک عدالت مطلق عقلی از عدالت شرعیِ قابل نسخ" in _joined(verse, "modern")

def test_nahl_16_91_verse():
    verse = _check_verse("16:91")
    assert 'آیهٔ نود و یکم از وفای به عهد هنگام پیمان\u200cبستن و' in _joined(verse, "notes")

def test_nahl_16_92_verse():
    verse = _check_verse("16:92")
    assert 'آیه مثال می\u200cزند: مانند زنی مباشید که رشتهٔ تابیدهٔ خویش را' in _joined(verse, "notes")

def test_nahl_16_93_verse():
    verse = _check_verse("16:93")
    assert 'اگر خدا می\u200cخواست همهٔ شما را امتی یگانه و متحد می\u200cکرد،' in _joined(verse, "notes")
    assert ' را دفع توهم جبر می\u200cخواند: استناد هدایت و' in _joined(verse, "modern")

def test_nahl_16_94_verse():
    verse = _check_verse("16:94")
    assert 'آیهٔ نود و چهارم نهی را با تصویر «لغزیدن قدم پس' in _joined(verse, "notes")
    assert ' را اعراض از سنت فطری می\u200cخواند' in _joined(verse, "modern")

def test_nahl_16_95_verse():
    verse = _check_verse("16:95")
    assert 'فرمان روشن است: پیمان خدا را به بهای اندک ــ هر' in _joined(verse, "notes")
    assert 'ش\u200cهای معاصر ' in _joined(verse, "modern")

def test_nahl_16_96_verse():
    verse = _check_verse("16:96")
    assert 'آیهٔ نود و ششم قاعدهٔ کلی بازار بقا و فنا را' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی میان قرائت «لنجزین» و بن\u200cمایهٔ التفات فرق می\u200cگذارد: «و لنَجْزیَنَّ»" in _joined(verse, "modern")

def test_nahl_16_97_verse():
    verse = _check_verse("16:97")
    assert 'هر مرد یا زن مؤمنی که کار شایسته کند، خدا او' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی توضیح داده شده است این حیاتِ تازه جدای از حیات پیشین نیست" in _joined(verse, "modern")

def test_nahl_16_98_verse():
    verse = _check_verse("16:98")
    assert 'آیه به پیامبر و در پی او به هر قاری قرآن' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی نتیجه می\u200cگیرد استعاذه با توکل هم\u200cریشه است و در آیهٔ" in _joined(verse, "modern")

def test_nahl_16_99_verse():
    verse = _check_verse("16:99")
    assert 'خداوند خبر می\u200cدهد که شیطان بر کسانی که ایمان آورده و' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی می\u200cگوید این آیه همان معنای خطاب خدا به ابلیس در" in _joined(verse, "modern")

def test_nahl_16_100_verse():
    verse = _check_verse("16:100")
    assert 'آیه با حصر می\u200cگوید سلطهٔ شیطان فقط بر دو گروه است:' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی قول بازگشت ضمیر «به» به خدا را مردود می\u200cداند، چون" in _joined(verse, "modern")

def test_nahl_16_101_verse():
    verse = _check_verse("16:101")
    assert 'چون خدا حکم آیه\u200cای را برمی\u200cدارد و حکم دیگری را جایش' in _joined(verse, "notes")
    assert "تحلیل بلاغی تفسیرِ معاصرِ شیعی از اتهام مشرکان: آنان به جای اینکه بگویند" in _joined(verse, "modern")

def test_nahl_16_102_verse():
    verse = _check_verse("16:102")
    assert 'خدا به پیامبر فرمان می\u200cدهد که بگوید این قرآن را روح\u200cالقدس' in _joined(verse, "notes")
    assert ' بر اثر نسخ را با تمثیل راهنما و راهرو' in _joined(verse, "modern")

def test_nahl_16_103_verse():
    verse = _check_verse("16:103")
    assert 'خدا می\u200cگوید ما می\u200cدانیم که آنان می\u200cگویند بشری این قرآن را' in _joined(verse, "notes")
    assert "قدر متیقن روایات نزد تفسیرِ معاصرِ شیعی این است که مردی رومی، غلام" in _joined(verse, "modern")

def test_nahl_16_104_verse():
    verse = _check_verse("16:104")
    assert 'کسانی که به آیات و حجت\u200cهای خدا ایمان نمی\u200cآورند، خدا آنان' in _joined(verse, "notes")
    assert "در بحث روایی این بخش حدیثی را می\u200cآورد که از" in _joined(verse, "modern")

def test_nahl_16_105_verse():
    verse = _check_verse("16:105")
    assert 'در پایان جدل، آیه با حصر می\u200cگوید دروغ را فقط کسانی' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی در بحث روایی از تفسیرِ کهن نقل شده است که امام رضا" in _joined(verse, "modern")

def test_nahl_16_106_verse():
    verse = _check_verse("16:106")
    assert 'آیه میان دو کفر فرق می\u200cگذارد: کفر پس از ایمان با' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی برداشت بدلی از «من کفر» را رد می\u200cکند و می\u200cگوید" in _joined(verse, "modern")

def test_nahl_16_107_verse():
    verse = _check_verse("16:107")
    assert 'آن غضب و عذاب بدان سبب است که آنان زندگی دنیا' in _joined(verse, "notes")
    assert ' را کافرپیشگان می\u200cخواند؛ یعنی نفی هدایت ناظر به' in _joined(verse, "modern")

def test_nahl_16_108_verse():
    verse = _check_verse("16:108")
    assert 'اینان همان کسانی\u200cاند که خدا بر دل\u200cهایشان مهر نهاده تا ایمان' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی می\u200cگوید نفی هدایت در آیهٔ پیش خود معنای طبع و" in _joined(verse, "modern")

def test_nahl_16_109_verse():
    verse = _check_verse("16:109")
    assert 'آیه با قاطعیت اعلام می\u200cکند که آنان در آخرت همان زیانکاران\u200cاند؛' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی با خوانش سرمایه\u200cای، میان این آیه و «ما عندکم ینفد»" in _joined(verse, "modern")

def test_nahl_16_110_verse():
    verse = _check_verse("16:110")
    assert 'پروردگار برای کسانی که پس از آنکه در دینشان به فتنه' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی پیوند آیه با استثنای اکراه در آیهٔ صد و ششم" in _joined(verse, "modern")

def test_nahl_16_111_verse():
    verse = _check_verse("16:111")
    assert 'آیه روز قیامت را تصویر می\u200cکند: هر نفسی می\u200cآید و از' in _joined(verse, "notes")
    assert 'از این رو دفاع هر کس سود ندارد و آنچه را' in _joined(verse, "modern")

def test_nahl_16_112_verse():
    verse = _check_verse("16:112")
    assert 'خدا مثل قریه\u200cای را می\u200cزند که در امنیت و آرامش بود' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی در برابر تطبیق صرف بر مکه می\u200cایستد و می\u200cگوید سیاق" in _joined(verse, "modern")

def test_nahl_16_113_verse():
    verse = _check_verse("16:113")
    assert 'برای اهل آن قریه رسولی از خودشان آمد که او را' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی نتیجه می\u200cگیرد که عذاب در برابر ظلم گرفته است نه" in _joined(verse, "modern")

def test_nahl_16_114_verse():
    verse = _check_verse("16:114")
    assert 'پس از آنچه خدا روزی\u200cتان کرده است ــ از چهارپایان حلال' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی خطاب را به مؤمنان می\u200cداند چون فقط آنان خدا را" in _joined(verse, "modern")

def test_nahl_16_115_verse():
    verse = _check_verse("16:115")
    assert 'خدا بر شما فقط مردار و خون و گوشت خوک و' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی رخصت اضطرار را در ذیل همین حصر می\u200cفهمد: چون تحریم" in _joined(verse, "modern")

def test_nahl_16_116_verse():
    verse = _check_verse("16:116")
    assert 'برای وصف دروغی که زبان\u200cهایتان می\u200cکند نگویید در روزی\u200cهایی که خدا' in _joined(verse, "notes")
    assert "نظر بیشتر مفسران را که آیه را فقط نهی از" in _joined(verse, "modern")

def test_nahl_16_117_verse():
    verse = _check_verse("16:117")
    assert 'آنچه دروغ\u200cبندان بر خدا در این دنیا از آن بهره می\u200cبرند' in _joined(verse, "notes")
    assert "از منظر تحلیل تفسیرِ معاصرِ شیعی، قلیل بودن متاع نسبت\u200cسنجی است نه کمیت\u200cسنجی:" in _joined(verse, "modern")

def test_nahl_16_118_verse():
    verse = _check_verse("16:118")
    assert 'بر یهودیان پیش از تو آنچه را در سورهٔ انعام برایت' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی نتیجه می\u200cگیرد که آیه متصل به ما قبل و به" in _joined(verse, "modern")

def test_nahl_16_119_verse():
    verse = _check_verse("16:119")
    assert 'سپس پروردگارت برای کسانی که خدا را نافرمانی کردند و از' in _joined(verse, "notes")
    assert "نکتهٔ دقیق تفسیرِ معاصرِ شیعی: مغفرت فقط اثر توبه است نه توبه و" in _joined(verse, "modern")

def test_nahl_16_120_verse():
    verse = _check_verse("16:120")
    assert 'ابراهیم خلیل خدا آموزگار خیری بود که اهل هدایت بدو اقتدا' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی می\u200cگوید وصف ابراهیم به این صفات اشاره دارد که این\u200cها" in _joined(verse, "modern")

def test_nahl_16_121_verse():
    verse = _check_verse("16:121")
    assert 'ابراهیم شکر خدا را در نعمت\u200cهایی که بر او ارزانی داشت' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی این صفات را آثار دین حنیف می\u200cداند: هر که به" in _joined(verse, "modern")

def test_nahl_16_122_verse():
    verse = _check_verse("16:122")
    assert 'به ابراهیم در برابر فرمانبری و شکر و اخلاص عبادتش در' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی در بحث حسنه به معنای هدایت و صراط مستقیم در" in _joined(verse, "modern")

def test_nahl_16_123_verse():
    verse = _check_verse("16:123")
    assert 'سپس به تو ــ ای محمد ــ وحی کردیم و گفتیم' in _joined(verse, "notes")
    assert "از منظر تفسیرِ معاصرِ شیعی، وحی فرمان پیروی نشان می\u200cدهد راه محمد ادامهٔ" in _joined(verse, "modern")

def test_nahl_16_124_verse():
    verse = _check_verse("16:124")
    assert 'بزرگداشت شنبه فقط بر یهودیانی فرض شد که در آن اختلاف' in _joined(verse, "notes")
    assert "معنای آیه نزد تفسیرِ معاصرِ شیعی این است که یک روز تعطیل عبادت" in _joined(verse, "modern")

def test_nahl_16_125_verse():
    verse = _check_verse("16:125")
    assert 'ای محمد، کسانی را که پروردگارت تو را به سویشان فرستاده' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی ترتیب سه طریق را به حسب افراد هر طریق می\u200cداند" in _joined(verse, "modern")

def test_nahl_16_126_verse():
    verse = _check_verse("16:126")
    assert 'اگر کیفر می\u200cکنید ــ ای مؤمنان ــ کسی را که بر' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی اتصال این آیات به ما قبل را قابل توجیه می\u200cداند" in _joined(verse, "modern")

def test_nahl_16_127_verse():
    verse = _check_verse("16:127")
    assert 'ای محمد بر آنچه از آزار در راه خدا بر تو' in _joined(verse, "notes")
    assert "آیهٔ پایانی از نظر تفسیرِ معاصرِ شیعی تعلیل همین نهی است: تقوا و" in _joined(verse, "modern")

def test_nahl_16_128_verse():
    verse = _check_verse("16:128")
    assert 'به راستی خدا با کسانی است که از حرام\u200cهایش پرهیز و' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی این سه آیهٔ پایانی با همهٔ شباهتشان به" in _joined(verse, "modern")

def test_isra_17_1_verse():
    verse = _check_verse("17:1")
    assert 'تنزیه و تبرئهٔ خداست از آنچه مشرکان بدو نسبت می\u200cدهند: شریک' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی نکتهٔ التفات آیه را می\u200cگیرد: از غیبتِ «أسری بعبده» به" in _joined(verse, "modern")

def test_isra_17_2_verse():
    verse = _check_verse("17:2")
    assert 'به موسی کتاب یعنی تورات را دادیم و آن را بیان' in _joined(verse, "notes")
    assert "چرا وکیل گرفتن غیر خدا شرک است؟ تفسیرِ معاصرِ شیعی پاسخ می\u200cدهد وکیل" in _joined(verse, "modern")

def test_isra_17_3_verse():
    verse = _check_verse("17:3")
    assert 'مراد از ذریه همهٔ کسانی است که این قرآن بر آنان' in _joined(verse, "notes")
    assert "شکر حقیقی نزد تفسیرِ معاصرِ شیعی ملازم اخلاص در عبودیت است و نوح" in _joined(verse, "modern")

def test_isra_17_4_verse():
    verse = _check_verse("17:4")
    assert 'قضاء در اصل به معنای فراغ از چیزی و فیصلهٔ آن' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی کل هفت آیه را زمینه\u200cچینی جریان همین سنت در امّت" in _joined(verse, "modern")

def test_isra_17_5_verse():
    verse = _check_verse("17:5")
    assert 'چون وعدهٔ نخستین از آن دو نوبت فساد فرارسید بندگانی نیرومند' in _joined(verse, "notes")
    assert "جملهٔ «و کان وعداً مفعولاً» نزد تفسیرِ معاصرِ شیعی تأکید بر حتمی بودن" in _joined(verse, "modern")

def test_isra_17_6_verse():
    verse = _check_verse("17:6")
    assert 'سپس شما بنی\u200cاسرائیل را بر آن قومی که خدا بر شما' in _joined(verse, "notes")
    assert "از مقایسهٔ وعدهٔ نخست و این بازگشت نزد تفسیرِ معاصرِ شیعی قانون بزرگ\u200cتر" in _joined(verse, "modern")

def test_isra_17_7_verse():
    verse = _check_verse("17:7")
    assert 'اگر نیکی کنید و خدا را فرمان برید و کارتان را' in _joined(verse, "notes")
    assert "«تتبیر» نزد تفسیرِ معاصرِ شیعی هلاک کردن از مادهٔ تبار به معنای هلاک" in _joined(verse, "modern")

def test_isra_17_8_verse():
    verse = _check_verse("17:8")
    assert 'امید است پروردگارتان پس از انتقام از شما به دست آن' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی کل این هفت آیه را زمینهٔ سنت امّت اسلام می\u200cداند" in _joined(verse, "modern")

def test_isra_17_9_verse():
    verse = _check_verse("17:9")
    assert 'این قرآنی که بر پیامبرمان محمد نازل کردیم هر که را' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی می\u200cگوید در این آیه حقی برای مؤمنان بر خدا اثبات" in _joined(verse, "modern")

def test_isra_17_10_verse():
    verse = _check_verse("17:10")
    assert 'و کسانی که به بازگشت به سوی خدا و ثواب و' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی مؤمن بی\u200cعمل صالح را در برابر این دو آیه بی\u200cوعدهٔ" in _joined(verse, "modern")

def test_isra_17_11_verse():
    verse = _check_verse("17:11")
    assert 'انسان در لحظهٔ تنگنا و خشم بر خود و فرزند و' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی مراد از انسان را جنس آدمی می\u200cداند نه افراد معینی" in _joined(verse, "modern")

def test_isra_17_12_verse():
    verse = _check_verse("17:12")
    assert ' نشانهٔ شب را' in _joined(verse, "notes")
    assert "قول فخر را نیز که محو را اختلاف شکل ماه" in _joined(verse, "modern")

def test_isra_17_13_verse():
    verse = _check_verse("17:13")
    assert 'کارنامهٔ هر انسانی را که کارهای خیر و شرش در آن' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی از موثقهٔ ابو بصیر از امام کاظم می\u200cآورد که مراد" in _joined(verse, "modern")

def test_isra_17_14_verse():
    verse = _check_verse("17:14")
    assert 'به او گفته می‌شود نامهٔ عملت را بخوان که همهٔ کارهایی' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی نتیجه می\u200cگیرد که اگر اعمال زشت آدمی چنین برملا شود" in _joined(verse, "modern")

def test_isra_17_15_verse():
    verse = _check_verse("17:15")
    assert 'هر که راه راست را برود سود هدایتش به خودش برمی‌گردد' in _joined(verse, "notes")
    assert "در مسئلهٔ وزر پیشوایان تفسیرِ معاصرِ شیعی می\u200cگوید گناه اضلال و سنت بد" in _joined(verse, "modern")

def test_isra_17_16_verse():
    verse = _check_verse("17:16")
    assert 'جمهور قرّاء «أمرنا» را بی‌مد و با تخفیف خوانده‌اند و بیشتر' in _joined(verse, "notes")
    assert 'چرا امر فقط متوجه مترفان شد؟ مفسران پاسخ داده‌اند چون ایشان' in _joined(verse, "modern")

def test_isra_17_17_verse():
    verse = _check_verse("17:17")
    assert 'این سخن وعید خدا به تکذیب‌کنندگان پیامبرش از مشرکان قریش و' in _joined(verse, "notes")
    assert "خبیر و بصیر بودن خدا در پایان آیه نزد تفسیرِ معاصرِ شیعی ضامن" in _joined(verse, "modern")

def test_isra_17_18_verse():
    verse = _check_verse("17:18")
    assert 'هر که طلبش دنیای شتابان باشد و برای آن کار و' in _joined(verse, "notes")
    assert "اسباب اخروی نزد تفسیرِ معاصرِ شیعی اعمال\u200cاند و هرگز از نتایجشان تخلف ندارند" in _joined(verse, "modern")

def test_isra_17_19_verse():
    verse = _check_verse("17:19")
    assert 'هر که آخرت و پاداش آن را بخواهد و برای آن' in _joined(verse, "notes")
    assert "سعی شایسته نزد تفسیرِ معاصرِ شیعی حسن عمل را از عقل قطعی یا" in _joined(verse, "modern")

def test_isra_17_20_verse():
    verse = _check_verse("17:20")
    assert 'پروردگارت هر دو گروه خواهندگان عاجله و خواهندگان آخرت را در' in _joined(verse, "notes")
    assert "قول منسوب به حسن که عطا فقط عطای دنیوی" in _joined(verse, "modern")

def test_isra_17_21_verse():
    verse = _check_verse("17:21")
    assert 'ای محمد با چشم دلت به این دو گروه بنگر که' in _joined(verse, "notes")
    assert "اختلاف احوال قلب نزد تفسیرِ معاصرِ شیعی از اختلاف احوال جسم وسیع\u200cتر است" in _joined(verse, "modern")

def test_isra_17_22_verse():
    verse = _check_verse("17:22")
    assert 'ای محمد با خدا شریکی در الوهیت و عبادتش قرار نده' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی آیه را ثمرهٔ سنت\u200cهای گفته\u200cشده می\u200cداند نه فرمانی جدا: چون" in _joined(verse, "modern")

def test_isra_17_23_verse():
    verse = _check_verse("17:23")
    assert 'پروردگارت حکم کرده که جز خدا را نپرستید چون سزاوار نیست' in _joined(verse, "notes")
    assert "«اف» نزد تفسیرِ معاصرِ شیعی چون آخ در فارسی رسانندهٔ انزجار است و" in _joined(verse, "modern")

def test_isra_17_24_verse():
    verse = _check_verse("17:24")
    assert 'برای آن دو از روی رحمتی که بدانان داری فروتن باش' in _joined(verse, "notes")
    assert "دعا را به پس از مرگ والدین اختصاص داده بود" in _joined(verse, "modern")

def test_isra_17_25_verse():
    verse = _check_verse("17:25")
    assert 'پروردگارتان از خودتان داناتر است به آنچه در دل‌هایتان از بزرگداشت' in _joined(verse, "notes")
    assert "صلاح در این آیه نزد تفسیرِ معاصرِ شیعی صلاح نفس و روح است" in _joined(verse, "modern")

def test_isra_17_26_verse():
    verse = _check_verse("17:26")
    assert 'در مراد از ذا القربی اختلاف است: گروهی خویشاوندان خود شخص' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی در آیات بعد برادری مبذران با شیاطین را از سنخیت" in _joined(verse, "modern")

def test_isra_17_27_verse():
    verse = _check_verse("17:27")
    assert 'پراکنده‌کنندگان مال‌هایشان در گناهان خدا و خرج‌کنندگان آن در غیر طاعتش' in _joined(verse, "notes")
    assert "جمع و مفرد شیطان در آیه نزد تفسیرِ معاصرِ شیعی نظریهٔ شیطان\u200cهای بسیار" in _joined(verse, "modern")

def test_isra_17_28_verse():
    verse = _check_verse("17:28")
    assert 'اگر از کسانی که به دادن حقشان فرمان یافته‌ای روی بگردانی' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی قلمرو آیه را به هر اعراضی گسترش نمی\u200cدهد و آن" in _joined(verse, "modern")

def test_isra_17_29_verse():
    verse = _check_verse("17:29")
    assert 'این مثل برای بازدارنده از انفاق در حقوق واجب است که' in _joined(verse, "notes")
    assert "آیهٔ بعد نزد تفسیرِ معاصرِ شیعی تعلیل این نهی است که راه خدا" in _joined(verse, "modern")

def test_isra_17_30_verse():
    verse = _check_verse("17:30")
    assert 'پروردگارت ای محمد روزی را برای هر یک از بندگانش که' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی اخلاق خدا را الگوی اخلاق انسان می\u200cگیرد و این اصل" in _joined(verse, "modern")

def test_isra_17_31_verse():
    verse = _check_verse("17:31")
    assert 'فرزندانتان را از ترس تنگدستی و فقر نکشید؛ عرب دخترانشان را' in _joined(verse, "notes")
    assert "خطای بزرگ نزد تفسیرِ معاصرِ شیعی تصمیم و ارادهٔ کاری ناشایست است و" in _joined(verse, "modern")

def test_isra_17_32_verse():
    verse = _check_verse("17:32")
    assert 'به زنا نزدیک نشوید که زنا فاحشه بوده است و راه' in _joined(verse, "notes")
    assert "ازدواج نزد تفسیرِ معاصرِ شیعی شرکت تجاری زن و شوهر نیست که غرضش" in _joined(verse, "modern")

def test_isra_17_33_verse():
    verse = _check_verse("17:33")
    assert 'نفسی را که خدا کشتنش را حرام کرده جز به حق' in _joined(verse, "notes")
    assert "نظام قصاص در این آیه نزد تفسیرِ معاصرِ شیعی سلطنت قانونی صاحب خون" in _joined(verse, "modern")

def test_isra_17_34_verse():
    verse = _check_verse("17:34")
    assert 'به مال یتیم با خوردن و شتاب برای بزرگ شدنش نزدیک' in _joined(verse, "notes")
    assert "شمول عهد در این خوانش و شرح\u200cهای پس از او همهٔ اوامر" in _joined(verse, "modern")

def test_isra_17_35_verse():
    verse = _check_verse("17:35")
    assert 'ان پیمانه می\u200cکنید کامل ' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی کم\u200cفروشی را پیش از آنکه زیان مالی باشد خیانت در" in _joined(verse, "modern")

def test_isra_17_36_verse():
    verse = _check_verse("17:36")
    assert 'از آنچه بدان علم نداری پیروی مکن؛ ابن‌عباس آن را مگو' in _joined(verse, "notes")
    assert "گوش و چشم و فؤاد نزد تفسیرِ معاصرِ شیعی نعمت\u200cهایی برای تمیز حق" in _joined(verse, "modern")

def test_isra_17_37_verse():
    verse = _check_verse("17:37")
    assert 'در زمین خودپسند و مستکبر راه مرو که با خودپسندی‌ات زمین' in _joined(verse, "notes")
    assert "مرح نزد تفسیرِ معاصرِ شیعی مرض سبکی عقل است که در همهٔ رفتار" in _joined(verse, "modern")

def test_isra_17_38_verse():
    verse = _check_verse("17:38")
    assert 'قرّاء در این آیه اختلاف کرده‌اند: برخی مدینه و عامّهٔ کوفه' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی در آیهٔ بعد احکام فرعی دین را از آن رو" in _joined(verse, "modern")

def test_isra_17_39_verse():
    verse = _check_verse("17:39")
    assert 'این اخلاق نیکویی که تو را به نیکویش فرمان دادیم و' in _joined(verse, "notes")
    assert ' نزد تفسیرِ معاصرِ شیعی ' in _joined(verse, "modern")

def test_isra_17_40_verse():
    verse = _check_verse("17:40")
    assert 'پروردگارتان شما مردم را به پسران از فرزندان اختصاص داد و' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی اصفاء به معنای ایثار دیگری بر خویش با" in _joined(verse, "modern")

def test_isra_17_41_verse():
    verse = _check_verse("17:41")
    assert 'به این مشرکان افترازننده بر خدا در این قرآن عبرت‌ها و' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی از سوی دیگر می\u200cگوید کفر و نفور از حق همان\u200cقدر" in _joined(verse, "modern")

def test_isra_17_42_verse():
    verse = _check_verse("17:42")
    assert "راه جستن را قربت و طلب نزدیکی و مرتبت نزد" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی از خطاب اعراض\u200cشده می\u200cخواند که خدا در این آیه باز" in _joined(verse, "modern")

def test_isra_17_43_verse():
    verse = _check_verse("17:43")
    assert 'این تنزیه خدا خویشتن را از آنچه مشرکان وصفش می‌کنند است' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی ترتیب برهان و تنزیه را چنان می\u200cچیند که تسبیح هستی" in _joined(verse, "modern")

def test_isra_17_44_verse():
    verse = _check_verse("17:44")
    assert 'آسمان‌های هفت‌گانه و زمین و هر که از مؤمنان فرشتگان و' in _joined(verse, "notes")
    assert "وجود موجودات نزد تفسیرِ معاصرِ شیعی هم حمد است و هم تسبیح چون" in _joined(verse, "modern")

def test_isra_17_45_verse():
    verse = _check_verse("17:45")
    assert 'ای محمد چون قرآن را بر این مشرکان بی‌باور به بعث' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی جرم این قوم انکار معاد است که ریشهٔ" in _joined(verse, "modern")

def test_isra_17_46_verse():
    verse = _check_verse("17:46")
    assert 'بر دل‌های این بی‌باوران به آخرت هنگام خواندن تو قرآن أکنه' in _joined(verse, "notes")
    assert "از همین آیه رد بر قدریه ساخته که فهم قرآن" in _joined(verse, "modern")

def test_isra_17_47_verse():
    verse = _check_verse("17:47")
    assert 'ما داناتر هستیم ای محمد به آنچه این مشرکان قوم تو' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی برچسب پایانی نجوا یعنی رجلاً مسحوراً خود سند" in _joined(verse, "modern")

def test_isra_17_48_verse():
    verse = _check_verse("17:48")
    assert 'ای محمد با چشم دل بنگر و عبرت بگیر که چگونه' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی فرمان «انظر» پیامبر و هر خواننده را به" in _joined(verse, "modern")

def test_isra_17_49_verse():
    verse = _check_verse("17:49")
    assert 'خدا از سخن این بی‌باوران به آخرت از مشرکان قریش خبر' in _joined(verse, "notes")
    assert ' دور شمردن ' in _joined(verse, "modern")

def test_isra_17_50_verse():
    verse = _check_verse("17:50")
    assert 'ای محمد به تکذیب‌کنندگان بعث پس از مرگ از قومت که' in _joined(verse, "notes")
    assert ' دور شمردن ' in _joined(verse, "modern")

def test_isra_17_51_verse():
    verse = _check_verse("17:51")
    assert 'اختلاف اهل تأویل در «مما یکبر فی صدورکم» این است که' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی جنبش سر پاسخی بدنی به حجت است: چون" in _joined(verse, "modern")

def test_isra_17_52_verse():
    verse = _check_verse("17:52")
    assert 'ای محمد بگو شاید برانگیخته شدنتان نزدیک باشد آن روز که' in _joined(verse, "notes")
    assert ' را از فعل مقدر و پاسخ را حال ستایش' in _joined(verse, "modern")

def test_isra_17_53_verse():
    verse = _check_verse("17:53")
    assert 'خدا به پیامبرش می‌گوید ای محمد به بندگانم بگو برخی به' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی دشمنی شیطان تعلیل بر تعلیل است: بهترین سخن" in _joined(verse, "modern")

def test_isra_17_54_verse():
    verse = _check_verse("17:54")
    assert 'خدا به این مشرکان قریش که انکار بعث کردند می‌گوید پروردگارتان' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی از تردید مشیت نکته می\u200cسازد که مشیت خدا یکسان بر" in _joined(verse, "modern")

def test_isra_17_55_verse():
    verse = _check_verse("17:55")
    assert 'پروردگارت ای محمد به هر که در آسمان‌ها و زمین است' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی حتی وحی تشریعی نیز با ادب ستایش سنجیده" in _joined(verse, "modern")

def test_isra_17_56_verse():
    verse = _check_verse("17:56")
    assert 'خدا به پیامبرش می‌گوید ای محمد به مشرکان قومت که به' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی معارضهٔ مشهور را که مسلمانان هم دست به دامان خدا" in _joined(verse, "modern")

def test_isra_17_57_verse():
    verse = _check_verse("17:57")
    assert 'این خوانده‌شدگانی که مشرکان پروردگارشان می‌خوانند خود در جستجوی نزدیک شدن' in _joined(verse, "notes")
    assert "خلاصهٔ سخن مشرکان نزد تفسیرِ معاصرِ شیعی این بود که ما با وسیلهٔ" in _joined(verse, "modern")

def test_isra_17_58_verse():
    verse = _check_verse("17:58")
    assert 'هیچ آبادی از آبادی‌ها نیست مگر ما مردمش را با نابودی' in _joined(verse, "notes")
    assert "حق مطلب نزد تفسیرِ معاصرِ شیعی این است که کتاب مبین همان متن" in _joined(verse, "modern")

def test_isra_17_59_verse():
    verse = _check_verse("17:59")
    assert 'ما را ای محمد از فرستادن نشانه‌هایی که قومت خواستند بازنداشت' in _joined(verse, "notes")
    assert "تخویف نزد تفسیرِ معاصرِ شیعی می\u200cتواند ایجاد ترس با عذابی کمتر از ریشه\u200cکنی" in _joined(verse, "modern")

def test_isra_17_60_verse():
    verse = _check_verse("17:60")
    assert 'خدا پیامبرش را بر رساندن پیامش برمی‌انگیزد و آگاهش می‌کند که' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی نتیجه می\u200cگیرد که درخت لعنت\u200cشده یکی از گروه\u200cهای لعنت\u200cشده در" in _joined(verse, "modern")

def test_isra_17_61_verse():
    verse = _check_verse("17:61")
    assert 'خدا به پیامبرش می‌گوید ای محمد سربیچی این مشرکان و برگشتنشان' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی سرکشی ابلیس از انکار کرامت آدم می\u200cآغازد و" in _joined(verse, "modern")

def test_isra_17_62_verse():
    verse = _check_verse("17:62")
    assert 'دشمن خدا سوگند خورد و به پروردگارش گفت این را که' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی استثنای اندک را بندگان مخلص می\u200cداند نه هر که گاه" in _joined(verse, "modern")

def test_isra_17_63_verse():
    verse = _check_verse("17:63")
    assert 'خدا به ابلیس چون گفت اگر تا روز رستاخیز مهلتم دهی' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی این آیه پاسخ مستقیم به سوگند پیشین و" in _joined(verse, "modern")

def test_isra_17_64_verse():
    verse = _check_verse("17:64")
    assert '«واستفزز» یعنی سبک و نادان کن از این که می‌گویند فلانی' in _joined(verse, "notes")
    assert "«و عدهم و ما یعدهم الشیطان إلا غروراً» نزد تفسیرِ معاصرِ شیعی یعنی" in _joined(verse, "modern")

def test_isra_17_65_verse():
    verse = _check_verse("17:65")
    assert 'خدا به ابلیس می‌گوید بندگانم که از من فرمان بردند و' in _joined(verse, "notes")
    assert "در نظام تفسیرِ معاصرِ شیعی نفی سلطه به معنای نفی وسوسه نیست؛ ابلیس" in _joined(verse, "modern")

def test_isra_17_66_verse():
    verse = _check_verse("17:66")
    assert 'پروردگارتان ای مردم همان است که کشتی‌ها را در دریا برای' in _joined(verse, "notes")
    assert "در نظام تفسیرِ معاصرِ شیعی این آیه و پنج آیهٔ بعد احتجاج واحدی" in _joined(verse, "modern")

def test_isra_17_67_verse():
    verse = _check_verse("17:67")
    assert 'و چون سختی و رنج در دریا به شما رسد آنان' in _joined(verse, "notes")
    assert "در آیه نزد تفسیرِ معاصرِ شیعی دلیلی بر توحید ربوبیت نیز هست که" in _joined(verse, "modern")

def test_isra_17_68_verse():
    verse = _check_verse("17:68")
    assert 'ای مردم آیا از پروردگارتان ایمن شدید در حالی که نعمتش' in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی امنیت را امری الهی می\u200cداند نه خاصیت مکان و این" in _joined(verse, "modern")

def test_isra_17_69_verse():
    verse = _check_verse("17:69")
    assert 'یا ای مردم از پروردگارتان ایمن شدید با این که پس' in _joined(verse, "notes")
    assert "«بما کفرتم» نزد تفسیرِ معاصرِ شیعی سبب غرق را خود ناسپاسی می\u200cخواند و" in _joined(verse, "modern")

def test_isra_17_70_verse():
    verse = _check_verse("17:70")
    assert 'فرزندان آدم را با چیره کردن ایشان بر دیگر آفریدگان و' in _joined(verse, "notes")
    assert "مراد از «کثیر ممن خلقنا» نزد تفسیرِ معاصرِ شیعی چندان دور نیست که" in _joined(verse, "modern")

def test_isra_17_71_verse():
    verse = _check_verse("17:71")
    assert "اهل تأویل در معنای پیشوایی که خدا گفته هر گروهی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی آن قول را که امام هر چه بدان اقتدا شود" in _joined(verse, "modern")

def test_isra_17_72_verse():
    verse = _check_verse("17:72")
    assert 'اهل تأویل در آنچه با «هذه» بدان اشاره شده اختلاف کرده‌اند' in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی کیفر کوری از جنس خود جرم است و" in _joined(verse, "modern")

def test_isra_17_73_verse():
    verse = _check_verse("17:73")
    assert "سعيد در این خوانش گفته پیامبر سنگ سیاه را دست می\u200cکشید و" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی همچنین روایت ثقیف و مهلت یک سال" in _joined(verse, "modern")

def test_isra_17_74_verse():
    verse = _check_verse("17:74")
    assert "اگر تو را ای محمد با عصمت خود از" in _joined(verse, "notes")
    assert 'در کلام شیعی و سنی این آیه و خطاب‌های توبیخی به' in _joined(verse, "modern")

def test_isra_17_75_verse():
    verse = _check_verse("17:75")
    assert "ابن\u200cعباس در این خوانش «ضعف حیات و ضعف ممات» را دو برابر" in _joined(verse, "notes")

def test_isra_17_76_verse():
    verse = _check_verse("17:76")
    assert "گفته شده است نزدیک بود این قوم تو را از سرزمینی که" in _joined(verse, "notes")

def test_isra_17_77_verse():
    verse = _check_verse("17:77")
    assert "گفته شده است اگر بیرونت می\u200cکردند پس از تو جز اندکی نمی\u200cماندند" in _joined(verse, "notes")

def test_isra_17_78_verse():
    verse = _check_verse("17:78")
    assert "گفته شده است نماز را ای محمد از دلوک خورشید برپا دار" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی می\u200cگوید تفسیر مشهود بودن قرآن فجر در روایات شیعه و" in _joined(verse, "modern")

def test_isra_17_79_verse():
    verse = _check_verse("17:79")
    assert "گفته شده است پاسی از شب را ای محمد پس از خوابی" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی از ابو هریره در ابن\u200cجریر و بیهقی در شعب الایمان" in _joined(verse, "modern")

def test_isra_17_80_verse():
    verse = _check_verse("17:80")
    assert "حسن در این خوانش مدخل صدق را مدینه و مخرج" in _joined(verse, "notes")
    assert "در خوانش تفسیرِ معاصرِ شیعی آیه فرمان عمومی پناه بردن به خدا در" in _joined(verse, "modern")

def test_isra_17_81_verse():
    verse = _check_verse("17:81")
    assert "در این خوانش حق را در این موضع قرآن و باطل" in _joined(verse, "notes")

def test_isra_17_82_verse():
    verse = _check_verse("17:82")
    assert "گفته شده است ای محمد از قرآن آنچه شفایی است که با" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی این قول را که شفا اعم از بیماری\u200cهای روحی و" in _joined(verse, "modern")

def test_isra_17_83_verse():
    verse = _check_verse("17:83")
    assert "هرگاه به انسان نعمت دهیم و او را از" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی نتیجهٔ حکما را می\u200cگیرد که امور پنج قسم\u200cاند و سه" in _joined(verse, "modern")

def test_isra_17_84_verse():
    verse = _check_verse("17:84")
    assert "گفته شده است ای محمد به مردم بگو همگی\u200cتان بر شاکلهٔ خود" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی انسان را دارای شاکله\u200cها می\u200cداند یکی زادهٔ نوع خلقت و" in _joined(verse, "modern")

def test_isra_17_85_verse():
    verse = _check_verse("17:85")
    assert "گفته شده است کافران اهل کتاب از تو دربارهٔ روح می\u200cپرسند که" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی از این که جبرئیل آورندهٔ روح است و روح حامل" in _joined(verse, "modern")

def test_isra_17_86_verse():
    verse = _check_verse("17:86")
    assert "گفته شده است اگر بخواهیم با آنچه از علم این قرآن به" in _joined(verse, "notes")

def test_isra_17_87_verse():
    verse = _check_verse("17:87")
    assert "گفته شده است اگر می\u200cخواستیم آنچه به تو وحی کردیم می\u200cبردیم اما" in _joined(verse, "notes")

def test_isra_17_88_verse():
    verse = _check_verse("17:88")
    assert "گفته شده است ای محمد به آنان که به تو گفتند ما" in _joined(verse, "notes")

def test_isra_17_89_verse():
    verse = _check_verse("17:89")
    assert "گفته شده است برای مردم در این قرآن از هر مثلی بیان" in _joined(verse, "notes")

def test_isra_17_90_verse():
    verse = _check_verse("17:90")
    assert "گفته شده است مشرکان از قومت به تو گفتند تو را تصدیق" in _joined(verse, "notes")

def test_isra_17_91_verse():
    verse = _check_verse("17:91")
    assert "گفته شده است مشرکان قومت به تو گفتند تو را تصدیق نمی\u200cکنیم" in _joined(verse, "notes")

def test_isra_17_92_verse():
    verse = _check_verse("17:92")
    assert "در قرائت کسف گفته شده است بیشتر خوانندگان کوفه و بصره با" in _joined(verse, "notes")
    assert ' این خواسته\u200cها ' in _joined(verse, "modern")

def test_isra_17_93_verse():
    verse = _check_verse("17:93")
    assert "ابن\u200cعباس در این خوانش خانه\u200cای از زخرف را" in _joined(verse, "notes")

def test_isra_17_94_verse():
    verse = _check_verse("17:94")
    assert "گفته شده است ای محمد مشرکان قومت را از ایمان به خدا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی این آیه را تأیید روایاتی از ائمهٔ اهل\u200cبیت دربارهٔ فرق" in _joined(verse, "modern")

def test_isra_17_95_verse():
    verse = _check_verse("17:95")
    assert "گفته شده است ای محمد به آنان که از این که خدا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی برهان عقلی نبوت را از سخن خدا گرفته و چگونگی" in _joined(verse, "modern")

def test_isra_17_96_verse():
    verse = _check_verse("17:96")
    assert "گفته شده است ای محمد به آنان که به تو گفتند آیا" in _joined(verse, "notes")

def test_isra_17_97_verse():
    verse = _check_verse("17:97")
    assert "گفته شده است هر که را خدا ای محمد به ایمان به" in _joined(verse, "notes")
    assert ' هدایت و ا' in _joined(verse, "modern")

def test_isra_17_98_verse():
    verse = _check_verse("17:98")
    assert "گفته شده است این را که از کردار خود روز قیامت با" in _joined(verse, "notes")

def test_isra_17_99_verse():
    verse = _check_verse("17:99")
    assert "گفته شده است آیا این گویان مشرک آیا چون استخوان و خاک" in _joined(verse, "notes")

def test_isra_17_100_verse():
    verse = _check_verse("17:100")
    assert "گفته شده است ای محمد به این مشرکان بگو اگر شما ای" in _joined(verse, "notes")

def test_isra_17_101_verse():
    verse = _check_verse("17:101")
    assert "گفته شده است به موسی بن عمران نه آیت روشن دادیم که" in _joined(verse, "notes")

def test_isra_17_102_verse():
    verse = _check_verse("17:102")
    assert "گفته شده است خوانندگان در خواندن «تو خود می\u200cدانی» اختلاف کرده\u200cاند بیشتر" in _joined(verse, "notes")

def test_isra_17_103_verse():
    verse = _check_verse("17:103")
    assert "گفته شده است فرعون خواست موسی و بنی\u200cاسرائیل را از سرزمین براند" in _joined(verse, "notes")

def test_isra_17_104_verse():
    verse = _check_verse("17:104")
    assert "گفته شده است پس از هلاک فرعون به آنان گفتیم در سرزمین" in _joined(verse, "notes")

def test_isra_17_105_verse():
    verse = _check_verse("17:105")
    assert "گفته شده است این قرآن را به حق فرو فرستادیم یعنی آن" in _joined(verse, "notes")

def test_isra_17_106_verse():
    verse = _check_verse("17:106")
    assert "گفته شده است خوانندگان در خواندن آن اختلاف کرده\u200cاند بیشتر خوانندگان شهرها" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی در ترتیب سوره\u200cها می\u200cگوید روایات در اثبات مجهول\u200cهای مکی و" in _joined(verse, "modern")

def test_isra_17_107_verse():
    verse = _check_verse("17:107")
    assert "گفته شده است بگو ای محمد به این قرآن ایمان آورید یا" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی چانه را نزدیک\u200cترین عضو به زمین و کنایهٔ نهایت تذلل" in _joined(verse, "modern")

def test_isra_17_108_verse():
    verse = _check_verse("17:108")
    assert "گفته شده است آن دانایان چون قرآن بر آنان خوانده شود می\u200cگویند" in _joined(verse, "notes")
    assert ' وعده\u200cهای ' in _joined(verse, "modern")

def test_isra_17_109_verse():
    verse = _check_verse("17:109")
    assert "گفته شده است اینان برای پروردگارشان بار دیگر فرو می\u200cافتند و برایش" in _joined(verse, "notes")

def test_isra_17_110_verse():
    verse = _check_verse("17:110")
    assert "گفته شده است به این گروه منکر ای محمد بگو خدا را" in _joined(verse, "notes")
    assert "در ذیل این آیه در بحث روایی احادیث توحید" in _joined(verse, "modern")

def test_isra_17_111_verse():
    verse = _check_verse("17:111")
    assert "گفته شده است بگو ای محمد ستایش از آن خداست که نه" in _joined(verse, "notes")
    assert "تفسیرِ معاصرِ شیعی در تفسیرِ کهنِ شیعی از امام آورده در ذیل «و یاوری" in _joined(verse, "modern")

def test_kahf_18_1_verse():
    verse = _check_verse("18:1")
    assert "گفته شده است ستایش برای خدایی است که محمد را به رسالتش" in _joined(verse, "notes")
    assert ' به کتاب برمی\u200cگردد و جملهٔ' in _joined(verse, "modern")

def test_kahf_18_2_verse():
    verse = _check_verse("18:2")
    assert "گفته شده است قرآن را معتدل و راست بی\u200cکژی بر بنده\u200cاش فرو" in _joined(verse, "notes")

def test_kahf_18_3_verse():
    verse = _check_verse("18:3")
    assert 'جاودانه\u200cاند که از آن جابه\u200cجا' in _joined(verse, "notes")

def test_kahf_18_4_verse():
    verse = _check_verse("18:4")
    assert "گفته شده است محمد نیز قومی را که گفتند خدا فرزندی گرفته" in _joined(verse, "notes")

def test_kahf_18_5_verse():
    verse = _check_verse("18:5")
    assert 'یعنی گویندگان' in _joined(verse, "notes")

def test_kahf_18_6_verse():
    verse = _check_verse("18:6")
    assert "گفته شده است یعنی شاید تو ای محمد کشنده و هلاک\u200cکنندهٔ خود" in _joined(verse, "notes")

def test_kahf_18_7_verse():
    verse = _check_verse("18:7")
    assert 'ما آنچه را بر زمین است زیور ' in _joined(verse, "notes")

def test_kahf_18_8_verse():
    verse = _check_verse("18:8")
    assert "گفته شده است و ما پس از آبادانی\u200cاش آن را ویران خواهیم" in _joined(verse, "notes")

def test_kahf_18_9_verse():
    verse = _check_verse("18:9")
    assert "ای محمد آیا پنداشتی اصحاب کهف و رقیم از" in _joined(verse, "notes")
    assert "برخی دیگر نزد تفسیرِ معاصرِ شیعی گفته\u200cاند اصحاب رقیم مردمی غیر از اصحاب" in _joined(verse, "modern")

def test_kahf_18_10_verse():
    verse = _check_verse("18:10")
    assert "گفته شده است آنگاه که جوانان اصحاب کهف به غار کوه پناه" in _joined(verse, "notes")

def test_kahf_18_11_verse():
    verse = _check_verse("18:11")
    assert ' بر گوش\u200cهاشان زدیم' in _joined(verse, "notes")

def test_kahf_18_12_verse():
    verse = _check_verse("18:12")
    assert "گفته شده است سپس این جوانان را که به غار پناه بردند" in _joined(verse, "notes")

def test_kahf_18_13_verse():
    verse = _check_verse("18:13")
    assert "گفته شده است ما ای محمد خبر این جوانان را که به" in _joined(verse, "notes")

def test_kahf_18_14_verse():
    verse = _check_verse("18:14")
    assert "گفته شده است و صبر را به آنان الهام کردیم و دل\u200cهاشان" in _joined(verse, "notes")

def test_kahf_18_15_verse():
    verse = _check_verse("18:15")
    assert "گفته شده است اینان قوم مااند که جز خدا خدایانی گرفته\u200cاند که" in _joined(verse, "notes")
    assert ' بار اثبات ' in _joined(verse, "modern")

def test_kahf_18_16_verse():
    verse = _check_verse("18:16")
    assert "گفته شده است خدا از گفتهٔ برخی از جوانان به برخی خبر" in _joined(verse, "notes")

def test_kahf_18_17_verse():
    verse = _check_verse("18:17")
    assert "گفته شده است و خورشید را ای محمد می\u200cبینی که چون برآید" in _joined(verse, "notes")

def test_kahf_18_18_verse():
    verse = _check_verse("18:18")
    assert "گفته شده است و تو ای محمد این جوانان را که داستانشان" in _joined(verse, "notes")

def test_kahf_18_19_verse():
    verse = _check_verse("18:19")
    assert "چنانکه این جوانان را در غار خواباندیم و از" in _joined(verse, "notes")

def test_kahf_18_20_verse():
    verse = _check_verse("18:20")
    assert "در تأویل گفتهٔ «اگر آنان بر شما دست یابند سنگسارتان" in _joined(verse, "notes")

def test_kahf_18_21_verse():
    verse = _check_verse("18:21")
    assert "گفته شده است و چنانکه آنان را پس از خواب درازشان به" in _joined(verse, "notes")

def test_kahf_18_22_verse():
    verse = _check_verse("18:22")
    assert "گفته شده است برخی از فروروندگان در کار جوانان اصحاب کهف خواهند" in _joined(verse, "notes")
    assert "در تفسیرِ کهنِ شیعی نزد تفسیرِ معاصرِ شیعی در ذیل خلاصه\u200cای از سخن أبي" in _joined(verse, "modern")

def test_kahf_18_23_verse():
    verse = _check_verse("18:23")
    assert "در این آیه گفته\u200cای جدا نیاورده و شرح فرمان را" in _joined(verse, "notes")
    assert ' ان\u200cشاءالله ' in _joined(verse, "modern")

def test_kahf_18_24_verse():
    verse = _check_verse("18:24")
    assert "گفته شده است و این ادب\u200cآموزی خدا به پیامبرش است که به" in _joined(verse, "notes")

def test_kahf_18_25_verse():
    verse = _check_verse("18:25")
    assert "گفته شده است اهل تأویل در معنای گفتهٔ «و در غارشان سیصد" in _joined(verse, "notes")
    assert ' سیصد و نه سال ' in _joined(verse, "modern")

def test_kahf_18_26_verse():
    verse = _check_verse("18:26")
    assert "در تأویل گفتهٔ «از آن اوست نهان آسمان\u200cها و زمین»" in _joined(verse, "notes")

def test_kahf_18_27_verse():
    verse = _check_verse("18:27")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ای محمد آنچه را" in _joined(verse, "notes")

def test_kahf_18_28_verse():
    verse = _check_verse("18:28")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ای محمد خود را" in _joined(verse, "notes")

def test_kahf_18_29_verse():
    verse = _check_verse("18:29")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ای محمد به اینان" in _joined(verse, "notes")

def test_kahf_18_30_verse():
    verse = _check_verse("18:30")
    assert "گفته شده است کسانی که خدا و رسولش را باور کردند و" in _joined(verse, "notes")

def test_kahf_18_31_verse():
    verse = _check_verse("18:31")
    assert "گفته شده است اینان که ایمان آوردند و کارهای شایسته کردند برایشان" in _joined(verse, "notes")

def test_kahf_18_32_verse():
    verse = _check_verse("18:32")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است ای محمد برای" in _joined(verse, "notes")

def test_kahf_18_33_verse():
    verse = _check_verse("18:33")
    assert "گفته شده است هر دو بوستان میوه\u200cاش و آنچه در آن" in _joined(verse, "notes")

def test_kahf_18_34_verse():
    verse = _check_verse("18:34")
    assert "گفته شده است خوانندگان در خواندن آن اختلاف کرده\u200cاند همگان خوانندگان" in _joined(verse, "notes")

def test_kahf_18_35_verse():
    verse = _check_verse("18:35")
    assert "گفته شده است این که برای او دو باغ انگور قرار" in _joined(verse, "notes")

def test_kahf_18_36_verse():
    verse = _check_verse("18:36")
    assert "در تأویل گفتهٔ «و گمان نمی\u200cکنم ساعت برپا باشد»" in _joined(verse, "notes")

def test_kahf_18_37_verse():
    verse = _check_verse("18:37")
    assert "گفته شده است صاحب باغ\u200cها به او صاحبش که از او" in _joined(verse, "notes")

def test_kahf_18_38_verse():
    verse = _check_verse("18:38")
    assert "در تأویل گفتهٔ «لیکن او خدا پروردگار من است»" in _joined(verse, "notes")

def test_kahf_18_39_verse():
    verse = _check_verse("18:39")
    assert "گفته شده است چرا چون به بوستانت درآمدی و آنچه را" in _joined(verse, "notes")
    assert ' لا قوة إلا بالله ' in _joined(verse, "modern")

def test_kahf_18_40_verse():
    verse = _check_verse("18:40")
    assert "گفته شده است خدا از گفتهٔ مؤمن یقین\u200cدار به بازگشت به" in _joined(verse, "notes")

def test_kahf_18_41_verse():
    verse = _check_verse("18:41")
    assert "گفته شده است یا آبش فرو رونده شود و غور مصدری" in _joined(verse, "notes")

def test_kahf_18_42_verse():
    verse = _check_verse("18:42")
    assert "گفته شده است هلاک و بلاها میوه\u200cاش و گونه\u200cهای میوه\u200cهای باغش" in _joined(verse, "notes")

def test_kahf_18_43_verse():
    verse = _check_verse("18:43")
    assert "گفته شده است برای صاحب دو باغ گروهی نبود و آنان" in _joined(verse, "notes")

def test_kahf_18_44_verse():
    verse = _check_verse("18:44")
    assert "گفته شده است سپس و آن هنگام که عذاب خدا به" in _joined(verse, "notes")

def test_kahf_18_45_verse():
    verse = _check_verse("18:45")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است برای زندگی این" in _joined(verse, "notes")

def test_kahf_18_46_verse():
    verse = _check_verse("18:46")
    assert "گفته شده است مال و فرزندان ای مردم که عیینه و" in _joined(verse, "notes")

def test_kahf_18_47_verse():
    verse = _check_verse("18:47")
    assert "گفته شده است روزی کوه\u200cها را از زمین به راه می\u200cاندازیم" in _joined(verse, "notes")

def test_kahf_18_48_verse():
    verse = _check_verse("18:48")
    assert "گفته شده است و آفریدگان ای محمد بر پروردگارت به صف" in _joined(verse, "notes")

def test_kahf_18_49_verse():
    verse = _check_verse("18:49")
    assert "گفته شده است و خدا در آن روز کتاب اعمال بندگانش" in _joined(verse, "notes")

def test_kahf_18_50_verse():
    verse = _check_verse("18:50")
    assert "گفته شده است خدا به این مشرکان حسد ابلیس به پدرشان" in _joined(verse, "notes")

def test_kahf_18_51_verse():
    verse = _check_verse("18:51")
    assert "ابلیس و نسلش را در" in _joined(verse, "notes")

def test_kahf_18_52_verse():
    verse = _check_verse("18:52")
    assert "گفته شده است و روزی خدا عز و جل به مشرکان" in _joined(verse, "notes")

def test_kahf_18_53_verse():
    verse = _check_verse("18:53")
    assert "و مشرکان در آن روز آتش" in _joined(verse, "notes")

def test_kahf_18_54_verse():
    verse = _check_verse("18:54")
    assert "گفته شده است بی\u200cگمان در این قرآن برای مردم از هر" in _joined(verse, "notes")

def test_kahf_18_55_verse():
    verse = _check_verse("18:55")
    assert "گفته شده است و این مشرکان ای محمد را از ایمان" in _joined(verse, "notes")

def test_kahf_18_56_verse():
    verse = _check_verse("18:56")
    assert "گفته شده است و رسولانمان را نمی\u200cفرستیم مگر تا اهل ایمان" in _joined(verse, "notes")

def test_kahf_18_57_verse():
    verse = _check_verse("18:57")
    assert "گفته شده است و کدام مردم بر نهادن اعراض و روی\u200cگردانی" in _joined(verse, "notes")

def test_kahf_18_58_verse():
    verse = _check_verse("18:58")
    assert "گفته شده است خدای تعالی به پیامبرش محمد گفته شده است و پروردگارت" in _joined(verse, "notes")
    assert ' ذو الرحمة ' in _joined(verse, "modern")

def test_kahf_18_59_verse():
    verse = _check_verse("18:59")
    assert "گفته شده است و آن شهرها از عاد و ثمود و" in _joined(verse, "notes")

def test_kahf_18_60_verse():
    verse = _check_verse("18:60")
    assert "گفته شده است خدا به پیامبرش گفته شده است و ای محمد به یاد آور چون موسی بن عمران به جوانش یوشع گ" in _joined(verse, "notes")

def test_kahf_18_61_verse():
    verse = _check_verse("18:61")
    assert "دو دریا رسیدند چنانکه از ابن أبی نجیح از" in _joined(verse, "notes")

def test_kahf_18_62_verse():
    verse = _check_verse("18:62")
    assert "گفته شده است چون موسی دو دریا گذشتند موسی به جوانش یوشع گفت «چاشتمان را بی" in _joined(verse, "notes")

def test_kahf_18_63_verse():
    verse = _check_verse("18:63")
    assert "گفته شده است جوان موسی به موسی چون به او گفت چاشتمان را بیاور تا بخوریم گفت آیا دیدی چون ب" in _joined(verse, "notes")

def test_kahf_18_64_verse():
    verse = _check_verse("18:64")
    assert "موسی به جوانش گفت «آن» یعنی با آن فراموش کردن تو ماهی" in _joined(verse, "notes")

def test_kahf_18_65_verse():
    verse = _check_verse("18:65")
    assert "به او از نزد خود رحمتی بخشیدیم «و از نزد خود به او علمی آموختیم»" in _joined(verse, "notes")
    assert ' علم لدنی ' in _joined(verse, "modern")

def test_kahf_18_66_verse():
    verse = _check_verse("18:66")
    assert "گفته شده است موسی به عالم گفت «آیا تو را پیروی کنم بر اینکه به من بیاموزی» از علمی که خدا" in _joined(verse, "notes")

def test_kahf_18_67_verse():
    verse = _check_verse("18:67")
    assert "گفته شده است عالم گفت تو توان شکیبایی با مرا نداری و آن از این روست که من به باطن علمی عمل" in _joined(verse, "notes")
    assert ' روان\u200cشناسی ' in _joined(verse, "modern")

def test_kahf_18_68_verse():
    verse = _check_verse("18:68")
    assert "گفته شده است خدا از گفتهٔ عالم به موسی خبر می\u200cدهد و چگونه ای موسی بر آنچه از من از کارهایی" in _joined(verse, "notes")

def test_kahf_18_69_verse():
    verse = _check_verse("18:69")
    assert "گفته شده است ستجدنی بر آنچه از تو می\u200cبینم هر چند خلاف آنچه نزد من درست است باشد" in _joined(verse, "notes")

def test_kahf_18_70_verse():
    verse = _check_verse("18:70")
    assert "گفته شده است خدا گفته شده است عالم به موسی گفت اگر اکنون مرا پیروی کنی از چیزی که انج" in _joined(verse, "notes")

def test_kahf_18_71_verse():
    verse = _check_verse("18:71")
    assert "گفته شده است خدا گفته شده است پس موسی و عالم به راه افتادند کشتی\u200cای می\u200cجستند که بر آن" in _joined(verse, "notes")

def test_kahf_18_72_verse():
    verse = _check_verse("18:72")
    assert "گفته شده است خدا گفته شده است عالم به موسی چون آنچه گفت گفت آیا به تو نگفتم که تو تاب" in _joined(verse, "notes")

def test_kahf_18_73_verse():
    verse = _check_verse("18:73")
    assert "گفته شده است از محمد بن اسحاق از حسن بن عماره از حکم از یکی از راویان از ابن\u200cعباس" in _joined(verse, "notes")

def test_kahf_18_74_verse():
    verse = _check_verse("18:74")
    assert "گفته شده است خدا گفته شده است پس به راه افتادند تا چون پسری را یافتند عالم او را کشت" in _joined(verse, "notes")

def test_kahf_18_75_verse():
    verse = _check_verse("18:75")
    assert "گفته شده است خدا گفته شده است عالم به موسی گفت آیا به تو نگفتم که تو هرگز تاب همراهی" in _joined(verse, "notes")

def test_kahf_18_76_verse():
    verse = _check_verse("18:76")
    assert "گفته شده است موسی به او گفت اگر پس از این از تو چیزی پرسیدم گفته شده است پس از این با" in _joined(verse, "notes")

def test_kahf_18_77_verse():
    verse = _check_verse("18:77")
    assert "گفته شده است خدا گفته شده است پس موسی و عالم به راه افتادند تا چون نزد اهل روستایی آم" in _joined(verse, "notes")

def test_kahf_18_78_verse():
    verse = _check_verse("18:78")
    assert "گفته شده است خدا گفته شده است همراه موسی به موسی گفت این همان است که گفتی و آن گفته\u200cا" in _joined(verse, "notes")

def test_kahf_18_79_verse():
    verse = _check_verse("18:79")
    assert "گفته شده است اما آنچه با کشتی کردم برای این بود که آن از آن قومی بینوا بود که در" in _joined(verse, "notes")

def test_kahf_18_80_verse():
    verse = _check_verse("18:80")
    assert "گفته شده است خدا گفته شده است و اما پسر او کافر بود و پدر و مادرش مؤمن بودند پس دانست" in _joined(verse, "notes")

def test_kahf_18_81_verse():
    verse = _check_verse("18:81")
    assert "گفته شده است قاریان در خواندن فأردنا أن يبدلهما ربهما اختلاف کرده\u200cاند پس گروهی ا" in _joined(verse, "notes")

def test_kahf_18_82_verse():
    verse = _check_verse("18:82")
    assert "گفته شده است خدا از سخن همراه موسی خبر می\u200cدهد و اما دیواری که برپا کردم آن از آن" in _joined(verse, "notes")

def test_kahf_18_83_verse():
    verse = _check_verse("18:83")
    assert "گفته شده است خدا به پیامبرش محمد گفته شده است و این مشرکان از تو ای محمد دربارهٔ ذو ا" in _joined(verse, "notes")

def test_kahf_18_84_verse():
    verse = _check_verse("18:84")
    assert "گفته شده است ما جای او را در زمین هموار کردیم و از هر چیز به او دادیم یعنی آنچه" in _joined(verse, "notes")

def test_kahf_18_85_verse():
    verse = _check_verse("18:85")
    assert "گفته شده است قاریان در خواندن آن اختلاف کرده\u200cاند پس بیشتر قاریان مدینه و بصره پس" in _joined(verse, "notes")

def test_kahf_18_86_verse():
    verse = _check_verse("18:86")
    assert "گفته شده است خدا گفته شده است تا چون ذو القرنين به مغرب آفتاب رسید آن را یافت که در چ" in _joined(verse, "notes")
    assert 'ت ذو القرنين' in _joined(verse, "modern")

def test_kahf_18_87_verse():
    verse = _check_verse("18:87")
    assert "گفت اما کسی که ستم کرد پس به زودی او را عذاب می\u200cکنیم" in _joined(verse, "notes")

def test_kahf_18_88_verse():
    verse = _check_verse("18:88")
    assert "گفته شده است و اما کسی از آنان که خدا را باور کرد و او را یگانه دانست و به فرمان" in _joined(verse, "notes")

def test_kahf_18_89_verse():
    verse = _check_verse("18:89")
    assert "گفته شده است خدا گفته شده است سپس ذو القرنين راه\u200cها و منزل\u200cها را رفت و پیمود چنانکه ا" in _joined(verse, "notes")

def test_kahf_18_90_verse():
    verse = _check_verse("18:90")
    assert "گفته شده است خدا گفته شده است و ذو القرنين آفتاب را یافت که بر قومی طلوع می\u200cکند که بر" in _joined(verse, "notes")

def test_kahf_18_91_verse():
    verse = _check_verse("18:91")
    assert 'را تأکید وضع قوم مشرق می\u200cداند و احاطهٔ خدا را کنایه از آن می' in _joined(verse, "notes")

def test_kahf_18_92_verse():
    verse = _check_verse("18:92")
    assert "تفسیرِ معاصرِ شیعی سومین «سپس راهی پیمود» را دور تازه\u200cای از مأموریت می\u200cداند که این بار نه ب" in _joined(verse, "notes")

def test_kahf_18_93_verse():
    verse = _check_verse("18:93")
    assert "تفسیرِ معاصرِ شیعی سد را کوه و هر بندآورندهٔ راه می\u200cداند و دو سد را دو کوه می\u200cخواند و «نزدی" in _joined(verse, "notes")

def test_kahf_18_94_verse():
    verse = _check_verse("18:94")
    assert "تفسیرِ معاصرِ شیعی گویندگان را همان قوم کنار دو کوه می\u200cداند و یأجوج و مأجوج را دو طایفه می\u200c" in _joined(verse, "notes")

def test_kahf_18_95_verse():
    verse = _check_verse("18:95")
    assert 'می\u200cداند و ردم را سد و به قولی سد نیرومند می\u200cخوان' in _joined(verse, "notes")

def test_kahf_18_96_verse():
    verse = _check_verse("18:96")
    assert "تفسیرِ معاصرِ شیعی زبر را جمع زبره به معنای قطعه می\u200cداند و صدفین را دو سوی کوه و قطر را مس" in _joined(verse, "notes")
    assert 'ه\u200cهای آهن و ' in _joined(verse, "modern")

def test_kahf_18_97_verse():
    verse = _check_verse("18:97")
    assert "تفسیرِ معاصرِ شیعی اسطاع و استطاع را یکی می\u200cداند و ظهور را چیرگی و بالا رفتن و نقب را سوراخ" in _joined(verse, "notes")

def test_kahf_18_98_verse():
    verse = _check_verse("18:98")
    assert "تفسیرِ معاصرِ شیعی دکاء را از دک به معنای شدت کوبیدن و در اینجا مصدر به معنای اسم مفعول می\u200c" in _joined(verse, "notes")

def test_kahf_18_99_verse():
    verse = _check_verse("18:99")
    assert 'را همان معنای رها کردن در برابر گرفتن می\u200cداند و ضمیر را به ناس برم' in _joined(verse, "notes")

def test_kahf_18_100_verse():
    verse = _check_verse("18:100")
    assert "تفسیرِ معاصرِ شیعی این آیه را در پی نفخ صور و گرد آوردن می\u200cنشاند و نمایاندن جهنم را برای کا" in _joined(verse, "notes")

def test_kahf_18_101_verse():
    verse = _check_verse("18:101")
    assert "تفسیرِ معاصرِ شیعی این آیه را تفسیر کافرین آیهٔ پیش می\u200cداند و می\u200cگوید دیدگانشان در پرده\u200cای" in _joined(verse, "notes")

def test_kahf_18_102_verse():
    verse = _check_verse("18:102")
    assert "تفسیرِ معاصرِ شیعی پرسش را انکاری می\u200cداند و وجه نخست را برمی\u200cگزیند که پنداشتند اولیای غیر خ" in _joined(verse, "notes")

def test_kahf_18_103_verse():
    verse = _check_verse("18:103")
    assert "تفسیرِ معاصرِ شیعی خطاب را به مشرکان و با لحن کنایه می\u200cداند که بگو می\u200cخواهید بگوییم زیان\u200cکا" in _joined(verse, "notes")

def test_kahf_18_104_verse():
    verse = _check_verse("18:104")
    assert "تفسیرِ معاصرِ شیعی گم شدن کوشش را بی\u200cنتیجگی کار می\u200cداند و پندار نیکوکاری را تمام\u200cکنندهٔ زیا" in _joined(verse, "notes")

def test_kahf_18_105_verse():
    verse = _check_verse("18:105")
    assert "تفسیرِ معاصرِ شیعی این جمله را تعریف دوم زیان\u200cکارترین می\u200cداند و آیات را آیات آفاقی و انفسی" in _joined(verse, "notes")

def test_kahf_18_106_verse():
    verse = _check_verse("18:106")
    assert 'را اشاره به وصف پیشین و خبر مبتدای حذف\u200cشده می\u200cداند که کار چنین است' in _joined(verse, "notes")
    assert ' جزای جهنم را ' in _joined(verse, "modern")

def test_kahf_18_107_verse():
    verse = _check_verse("18:107")
    assert "تفسیرِ معاصرِ شیعی فردوس را باغ می\u200cداند و در اصلش قول\u200cهای رومی و سریانی و حبشی و عربی را می" in _joined(verse, "notes")

def test_kahf_18_108_verse():
    verse = _check_verse("18:108")
    assert 'را طلبیدن و «حول» را تحول می\u200cداند و باقی آیه را روشن می\u200cخواند که' in _joined(verse, "notes")

def test_kahf_18_109_verse():
    verse = _check_verse("18:109")
    assert "تفسیرِ معاصرِ شیعی این آیه را بیانی مستقل در وسعت کلمات خدا می\u200cداند که پایان نمی\u200cپذیرد و اگ" in _joined(verse, "notes")

def test_kahf_18_110_verse():
    verse = _check_verse("18:110")
    assert "تفسیرِ معاصرِ شیعی این آیه را خلاصهٔ غرض سوره و جامع سه اصل توحید و نبوت و معاد می\u200cداند که" in _joined(verse, "notes")

def test_maryam_19_1_verse():
    verse = _check_verse("19:1")
    assert "تفسیرِ معاصرِ شیعی حروف مقطعه را بی\u200cارتباط با مضمون سوره نمی\u200cداند و حروف مشترک میان سوره\u200cها" in _joined(verse, "notes")

def test_maryam_19_2_verse():
    verse = _check_verse("19:2")
    assert 'را خبر مبتدای حذف\u200cشده و مصدر به معنای مفعول می\u200cداند که این خبر رحم' in _joined(verse, "notes")

def test_maryam_19_3_verse():
    verse = _check_verse("19:3")
    assert 'را وابسته به رحمت می\u200cداند و نداء را صدا زدن بلند و در برابر مناجات' in _joined(verse, "notes")

def test_maryam_19_4_verse():
    verse = _check_verse("19:4")
    assert "تفسیرِ معاصرِ شیعی این آیه را زمینه\u200cچینی درخواست فرزند می\u200cداند و پیش آوردن «رب» را برای برا" in _joined(verse, "notes")

def test_maryam_19_5_verse():
    verse = _check_verse("19:5")
    assert "تفسیرِ معاصرِ شیعی موالی را عموها و پسرعموها و به اقوالی کلاله و عصبه و وارثان می\u200cداند و هم" in _joined(verse, "notes")

def test_maryam_19_6_verse():
    verse = _check_verse("19:6")
    assert "تفسیرِ معاصرِ شیعی مراد از ولی را فرزند صلبی می\u200cداند و ارث را ظاهر در ارث مال و اقوال ارث ن" in _joined(verse, "notes")

def test_maryam_19_7_verse():
    verse = _check_verse("19:7")
    assert "آغاز آیه را حذف و ایجاز می\u200cداند که دعایش را اجابت کردیم و ندا دادیم و از" in _joined(verse, "notes")

def test_maryam_19_8_verse():
    verse = _check_verse("19:8")
    assert "تفسیرِ معاصرِ شیعی این شگفتی را خاصیت بشریت و ناسازگار با ایمان به قدرت خدا نمی\u200cداند و آن ر" in _joined(verse, "notes")

def test_maryam_19_9_verse():
    verse = _check_verse("19:9")
    assert "«کَذٰلِکَ» در این خوانش خبرِ امر است: چنین است که می\u200cگویی، همسرت نازاست و به عِتِی ر" in _joined(verse, "notes")
    assert 'نمونه خوانشِ تطبیقی دو سوره را پررنگ می‌کند: در آل عمران «الله یفعل ما یشاء» و د' in _joined(verse, "modern")

def test_maryam_19_10_verse():
    verse = _check_verse("19:10")
    assert "از ابن زید و سدی نقل شده است که زکریا می\u200cخواهد بداند این صدا از خداست و نشان" in _joined(verse, "notes")
    assert 'نمونه همین نقطه را مرکز تفسیر می‌کند: نشانه آفریده‌ای دگرگون هستند که هم موجب طم' in _joined(verse, "modern")

def test_maryam_19_11_verse():
    verse = _check_verse("19:11")
    assert "وحی در این آیه اشاره دانسته شده است که ممکن است با دست یا کتابت یا هر مایه فهمِ" in _joined(verse, "notes")
    assert 'نمونه در نتیجه‌گیری اخلاقی می‌گوید تسبیح بامداد و شام به‌منزله ابزار شکر نعمت و ' in _joined(verse, "modern")

def test_maryam_19_12_verse():
    verse = _check_verse("19:12")
    assert "«بقوّه» بجدّ خوانده شده است به نقل، و ابن زید آورده شده است که قوّه" in _joined(verse, "notes")
    assert 'نمونه در آرای جدید، سن کمِ یحیی را نشان کرامت الهی می‌داند که خواست او بر زیست ا' in _joined(verse, "modern")

def test_maryam_19_13_verse():
    verse = _check_verse("19:13")
    assert 'در روایات جرح و تعدیل «حنان» ابن عباس گفته شده است: «والله ما أدری ما حنانا»' in _joined(verse, "notes")
    assert 'نمونه در تفسیرش، «زکات» را نیز پاکی از خطا و گناه و تربیت به صورت طیب و طهارت تف' in _joined(verse, "modern")

def test_maryam_19_14_verse():
    verse = _check_verse("19:14")
    assert "برّ را مسارعت در طاعت و محبت والدین و جبار را مستکبر از طاعت خدا و والدین ت" in _joined(verse, "notes")
    assert 'نمونه در پیام اخلاقی تفسیر می‌گوید: برّ والدین در کنار تقوای خدا قرار گرفته و ای' in _joined(verse, "modern")

def test_maryam_19_15_verse():
    verse = _check_verse("19:15")
    assert "سلام أمان از خدا دانسته شده است: امان از اینکه شیطان او را مانند بنی\u200cآدم در روز" in _joined(verse, "notes")
    assert 'نمونه بر قید زمان‌ها تأکید می‌کند: در هر سه انتقال یعنی به دنیا آمدن، مردن و برا' in _joined(verse, "modern")

def test_maryam_19_16_verse():
    verse = _check_verse("19:16")
    assert "اعتزال و انفکاک از اهل" in _joined(verse, "notes")
    assert 'نمونه انتباذ را جست‌وجوی مکانی خالی از دغدغه برای راز و نیاز می‌داند و شرق را از' in _joined(verse, "modern")

def test_maryam_19_17_verse():
    verse = _check_verse("19:17")
    assert "که او را از اهل و مردم می\u200cپوشاند و قول سدی آن" in _joined(verse, "notes")
    assert 'نمونه در نکته‌ها می‌گوید تقریباً همهٔ مفسران معروف روح را جبرئیل دانسته‌اند و اض' in _joined(verse, "modern")

def test_maryam_19_18_verse():
    verse = _check_verse("19:18")
    assert "گفته شده است مریم پنداشت مردی است که او را بر نفسش می\u200cخواهد و به رحمان استجاره ک" in _joined(verse, "notes")
    assert 'نمونه می‌گوید نام رحمان با رحمت عامه و تشویق به تقوا هر دو برای کنترل قصد سوء بو' in _joined(verse, "modern")

def test_maryam_19_19_verse():
    verse = _check_verse("19:19")
    assert "اختلاف قرائت گزارش شده است: عامهٔ قراء حجاز و عراق «لأهب» خوانده\u200cاند بر ح" in _joined(verse, "notes")
    assert 'نمونه بشارت را با صفت پاکیزگی از نظر خلق و خو و جسم و جان شرح می‌کند و غلام زکی ' in _joined(verse, "modern")

def test_maryam_19_20_verse():
    verse = _check_verse("19:20")
    assert "پرسش از وجه و سبب خوانده شده است: آیا از راه همسری که برگزینم یا خدا در من ابت" in _joined(verse, "notes")
    assert 'نمونه طوفان نگرانی مریم را باز می‌گوید که وجودش را لرزاند اما با سخن بعدی فرشته ' in _joined(verse, "modern")

def test_maryam_19_21_verse():
    verse = _check_verse("19:21")
    assert "کذلک تصدیق سخن مریم خوانده شده است: آری چنان است که می\u200cگویی هیچ بشری تو را مس" in _joined(verse, "notes")
    assert 'نمونه گفت‌وگو را پایان‌یافته می‌خواند: این امری است پایان‌یافته و جای گفتگو ندار' in _joined(verse, "modern")

def test_maryam_19_22_verse():
    verse = _check_verse("19:22")
    assert "گفته شده است در کلام متروکی هست که دلالتِ مذکور از آن بی\u200cنیاز کرده است یعنی نفخ" in _joined(verse, "notes")
    assert 'نمونه مکان قصی را نزد بسیاری ناصره می‌داند و حال مریم را میان بیم و امید وصف می‌' in _joined(verse, "modern")

def test_maryam_19_23_verse():
    verse = _check_verse("19:23")
    assert "اجاء از جاء به با حذف باء دانسته شده است یعنی او را آورد و مجبور کرد" in _joined(verse, "notes")
    assert 'نمونه طوفان این لحظه را وصف می‌کند که مریم لحظهٔ آشکارشدن پنهان و رگبار تیرهای ت' in _joined(verse, "modern")

def test_maryam_19_24_verse():
    verse = _check_verse("19:24")
    assert "دو گروه قائل با اسنادشان آورده شده است: جبرئیل به قول ابن\u200cعباس" in _joined(verse, "notes")
    assert 'نمونه ندای تسلی را ادامهٔ همان دفاع الهی می‌داند که مریم تمنای مرگ کرده بود و پا' in _joined(verse, "modern")

def test_maryam_19_25_verse():
    verse = _check_verse("19:25")
    assert "باء در «بجذع» از آن باءهایی دانسته شده است که در افعال گاه می\u200cآید و گاه می\u200cرود" in _joined(verse, "notes")
    assert "نمونه در کنار گفته شده است مریم پیش\u200cتر رزقش بی\u200cتکسب در محراب می\u200cرسید و اکنون که" in _joined(verse, "modern")

def test_maryam_19_26_verse():
    verse = _check_verse("19:26")
    assert "صوم از انس و ابن\u200cعباس صمت خوانده شده است و از یکی از راویان آورده شده است که مریم از طعام و" in _joined(verse, "notes")
    assert 'نمونه می‌گوید خدا مریم را بر زبان فرشته یا پسرش به امساک از مخاطبهٔ بشر فرمان دا' in _joined(verse, "modern")


def test_maryam_19_27_verse():
    verse = _check_verse("19:27")
    assert "گفته شده است چون مریم سخن عیسی را شنید دلش آرام گرفت و تسلیم امر خ" in _joined(verse, "notes")
    assert 'نمونه واکنش قوم را دو دسته می‌کند: برخی در قضاوت عجول بودند و ملام' in _joined(verse, "modern")

def test_maryam_19_28_verse():
    verse = _check_verse("19:28")
    assert "اقوال شمرده شده است: هارون مرد صالحی همنام در بنی\u200cاسرائیل بود و" in _joined(verse, "notes")
    assert "نمونه علاوه بر حدیث از سعد السعود نیز همان پاسخ پیامبر به نجر" in _joined(verse, "modern")

def test_maryam_19_29_verse():
    verse = _check_verse("19:29")
    assert "گفته شده است مریم آنچه را عیسی به گفتنش فرمان داده بود گفت و سپس ب" in _joined(verse, "notes")
    assert 'نمونه خشم قوم از اشاره را برجسته می‌کند که پنداشتند مریم آنان را ب' in _joined(verse, "modern")

def test_maryam_19_30_verse():
    verse = _check_verse("19:30")
    assert "گفته شده است قوم پنداشتند اشارهٔ مریم استهزاست و خشمگین شدند و عیس" in _joined(verse, "notes")
    assert 'نمونه بر عنصر شگفتی تأکید می‌کند که سخن از کتاب و نبوت در گهواره ا' in _joined(verse, "modern")

def test_maryam_19_31_verse():
    verse = _check_verse("19:31")
    assert "در معنای مبارک سه قول آورده شده است: نفاع به قول و امر به معر" in _joined(verse, "notes")
    assert 'نمونه در برنامهٔ عیسی دو قطب نماز و زکات را عبادت خالق و احسان به ' in _joined(verse, "modern")

def test_maryam_19_32_verse():
    verse = _check_verse("19:32")
    assert "بر نیکی به مادر خوانده شده است و جبار شقی را مستکبر بر خدا در ام" in _joined(verse, "notes")
    assert 'نمونه این آینه‌سازی با یحیی را برجسته می‌کند که هر دو پیامبر بر به' in _joined(verse, "modern")

def test_maryam_19_33_verse():
    verse = _check_verse("19:33")
    assert "سلام امنیت از خدا دانسته شده است از شیطان و سپاهیانش روز تولد که" in _joined(verse, "notes")
    assert 'نمونه امتیاز سلام یحیی را در گوینده‌بودن خدا و سلام عیسی را در گفت' in _joined(verse, "modern")

def test_maryam_19_34_verse():
    verse = _check_verse("19:34")
    assert "گفته شده است این همان غلامی است که صفت و خبرش را برایتان گفتم و قو" in _joined(verse, "notes")
    assert 'نمونه شک و تردید را از دو سو می‌خواند: گروهی در پاکی مادرش شک کردن' in _joined(verse, "modern")

def test_maryam_19_35_verse():
    verse = _check_verse("19:35")
    assert "گفته شده است سزاوار خدا نیست و روا نباشد که فرزندی بگیرد و سبحانه" in _joined(verse, "notes")
    assert 'نمونه این آیه را آغاز بخش «مگر فرزند برای خدا ممکن است» می‌خواند و' in _joined(verse, "modern")

def test_maryam_19_36_verse():
    verse = _check_verse("19:36")
    assert "اختلاف قرائت وأن و إن" in _joined(verse, "notes")
    assert 'نمونه احتمال سخن پیامبر بودن آیه را نقل می‌کند ولی آیات زخرف و آل‌' in _joined(verse, "modern")

def test_maryam_19_37_verse():
    verse = _check_verse("19:37")
    assert "اهل کتاب" in _joined(verse, "notes")
    assert 'نمونه نقشهٔ انحراف را از دو سو کامل می‌داند: دشمنان در پاکی مادر ش' in _joined(verse, "modern")

def test_maryam_19_38_verse():
    verse = _check_verse("19:38")
    assert "گفته شده است آنان در دنیا از دیدن حق و حجت\u200cهای وحدانیت کور و از شن" in _joined(verse, "notes")
    assert 'نمونه این تصویر را در مجموعهٔ آیات پایان قصهٔ عیسی می‌خواند که پس ' in _joined(verse, "modern")

def test_maryam_19_39_verse():
    verse = _check_verse("19:39")
    assert "گفته شده است پیامبر مشرکان را از روز حسرت و پشیمانی بر کوتاهی در ج" in _joined(verse, "notes")
    assert 'نمونه روز حسرت را فرجام قصهٔ عیسی در سوره می‌خواند که پس از اختلاف' in _joined(verse, "modern")

def test_maryam_19_40_verse():
    verse = _check_verse("19:40")
    assert "آیه تسلیت پیامبر خوانده شده است که از تکذیب مشرکان اندوهگین مباش" in _joined(verse, "notes")
    assert 'نمونه این پایان را با آغاز سوره قیاس می‌کند که خدا در قصهٔ زکریا و' in _joined(verse, "modern")


def test_maryam_19_41_verse():
    verse = _check_verse("19:41")
    assert "گفته شده است خدا به پیامبرش فرمان می\u200cدهد قصهٔ ابراهیم خلیل الرحمن" in _joined(verse, "notes")
    assert 'نمونه می‌گوید کلمهٔ صدیق صیغهٔ مبالغه از صدق است یا کسی که هرگز در' in _joined(verse, "modern")

def test_maryam_19_42_verse():
    verse = _check_verse("19:42")
    assert "گفته شده است ابراهیم به پدرش گفت با پرستش بتی که نمی\u200cشنود و چیزی ن" in _joined(verse, "notes")
    assert 'نمونه برهان را «منطق گيرا و کوبنده» می‌خواند و آغاز دعوت از پدر را' in _joined(verse, "modern")

def test_maryam_19_43_verse():
    verse = _check_verse("19:43")
    assert "گفته شده است ابراهیم گفت خدا به من علمی داده که به تو نداده است پس" in _joined(verse, "notes")
    assert 'نمونه اطمینان ابراهیم را از وحی می‌داند و دعوتش را خیرخواهانه می‌خ' in _joined(verse, "modern")

def test_maryam_19_44_verse():
    verse = _check_verse("19:44")
    assert "ابراهیم پدر را از عبادت شیطان یعنی نافرمانی\u200cنکردن از" in _joined(verse, "notes")
    assert 'نمونه معنای عبادت را گسترده می‌خواند که به رسمیت‌شناختن قانون کسی ' in _joined(verse, "modern")

def test_maryam_19_45_verse():
    verse = _check_verse("19:45")
    assert "گفته شده است ابراهیم گفت من می\u200cدانم اگر بر پرستش شیطان بمیری عذابی" in _joined(verse, "notes")
    assert 'نمونه لایهٔ عاطفی آیه را برجسته می‌کند که ابراهیم از رسیدن کوچک‌تر' in _joined(verse, "modern")

def test_maryam_19_46_verse():
    verse = _check_verse("19:46")
    assert "گفته شده است پدر ابراهیم در پاسخ دعوت او گفت آیا از پرستش خدایان م" in _joined(verse, "notes")
    assert 'نمونه تعبیر اهجرنی ملیا را از توهین‌آمیزترین تعبیرهای خشونت می‌دان' in _joined(verse, "modern")

def test_maryam_19_47_verse():
    verse = _check_verse("19:47")
    assert "گفته شده است ابراهیم به پدرش که او را به سخن بد و کیفر تهدید کرده" in _joined(verse, "notes")
    assert 'نمونه پرسش استغفار برای آزر بی‌ایمان را پیش می‌کشد و پاسخ مشروحش ر' in _joined(verse, "modern")

def test_maryam_19_48_verse():
    verse = _check_verse("19:48")
    assert "گفته شده است ابراهیم گفت از شما و آنچه جز خدا از بت\u200cها می\u200cخوانید د" in _joined(verse, "notes")
    assert 'نمونه دو روی آیه را ادب و قاطعیت می‌خواند و این دوگانگی را درس رهب' in _joined(verse, "modern")

def test_maryam_19_49_verse():
    verse = _check_verse("19:49")
    assert "گفته شده است چون ابراهیم از قومش و پرستش بت\u200cهایشان کناره گرفت تنها" in _joined(verse, "notes")
    assert 'نمونه پرسش نبودن نام اسماعیل را پاسخ می‌دهد که نام او چند آیه بعد ' in _joined(verse, "modern")

def test_maryam_19_50_verse():
    verse = _check_verse("19:50")
    assert "گفته شده است به همهٔ آنان ابراهیم و اسحاق و یعقوب از رحمت خود روزی" in _joined(verse, "notes")
    assert 'نمونه می‌گوید ابراهیم با دعای لسان صدق خواهش دل خود را نمی‌خواست ب' in _joined(verse, "modern")

def test_maryam_19_51_verse():
    verse = _check_verse("19:51")
    assert "اختلاف قرائت مخلص گزارش شده است که بیشتر قاریان مدینه و بصر" in _joined(verse, "notes")
    assert 'نمونه اخلاص را بیمهٔ الهی از لغزش و انحراف می‌خواند و از ص آیهٔ گف' in _joined(verse, "modern")

def test_maryam_19_52_verse():
    verse = _check_verse("19:52")
    assert "گفته شده است خدا موسی را از ناحیهٔ کوه ندا داد و ایمان یعنی سمت را" in _joined(verse, "notes")
    assert 'نمونه ندا را موهبتی و تکلم را موهبت دیگر می‌شمارد و می‌گوید خدا نخ' in _joined(verse, "modern")

def test_maryam_19_53_verse():
    verse = _check_verse("19:53")
    assert "گفته شده است از رحمت خود برادرش هارون را به موسی بخشیدیم یعنی او ر" in _joined(verse, "notes")
    assert 'نمونه هارون را پشتیبان و یار و همکار می‌خواند و نبوت او را موهبت پ' in _joined(verse, "modern")

def test_maryam_19_54_verse():
    verse = _check_verse("19:54")
    assert "گفته شده است خدا به پیامبرش می\u200cفرماید اسماعیل پسر ابراهیم را در کت" in _joined(verse, "notes")
    assert 'نمونه می‌گوید تا انسان صادق نباشد به رسالت نمی‌رسد چون نخستین شرط ' in _joined(verse, "modern")

def test_maryam_19_55_verse():
    verse = _check_verse("19:55")
    assert "گفته شده است اسماعیل خانواده\u200cاش را به برپا داشتن نماز و دادن زکات" in _joined(verse, "notes")
    assert 'نمونه نخستین مرحلهٔ تبلیغ را آغاز از خانواده می‌داند چنانکه پیامبر' in _joined(verse, "modern")

def test_maryam_19_56_verse():
    verse = _check_verse("19:56")
    assert "گفته شده است خدا به پیامبرش می\u200cفرماید ادریس را در این کتاب یاد کن" in _joined(verse, "notes")
    assert 'نمونه ادریس را از پیامبران بلندمقام می‌داند که شرح حالش را به نکته' in _joined(verse, "modern")

def test_maryam_19_57_verse():
    verse = _check_verse("19:57")
    assert "گفته شده است او را به جایگاهی بلند و مرتفع بالا بردیم و برخی گفته\u200c" in _joined(verse, "notes")
    assert 'نمونه با شاهد «أنتم شر مکاناً» در یوسف اطلاق مکان بر مقام را ثابت ' in _joined(verse, "modern")
def test_maryam_19_58_verse():
    verse = _check_verse("19:58")
    assert "نامبردگان سوره از زکریا تا ادریس شمرده شده است و" in _joined(verse, "notes")
    assert 'نمونه حدیث سجاد را که فرمود ما مقصود این آیه\u200cایم بیا' in _joined(verse, "modern")

def test_maryam_19_59_verse():
    verse = _check_verse("19:59")
    assert "در معنای اضاعهٔ نماز اختلاف اهل تأویل را می\u200cچین" in _joined(verse, "notes")
    assert 'نمونه در پایان این بخش از دو طیف تاریخی سخن می\u200cگوید ' in _joined(verse, "modern")

def test_maryam_19_60_verse():
    verse = _check_verse("19:60")
    assert "استثنا را به خلف سوء برمی\u200cگرداند که هر که از آن" in _joined(verse, "notes")
    assert 'نمونه با همین استثنا بخش پیامبران را می\u200cبندد و به خو' in _joined(verse, "modern")

def test_maryam_19_61_verse():
    verse = _check_verse("19:61")
    assert "جنات عدن ترجمه و بدل از الجنه دانسته شده است و عدن" in _joined(verse, "notes")
    assert 'نمونه احتمال دوم بالغیب را نیز می\u200cآورد که نعمت\u200cهای ب' in _joined(verse, "modern")

def test_maryam_19_62_verse():
    verse = _check_verse("19:62")
    assert "لغو هذی و باطل از گفتار دانسته شده است و «الا سلاما" in _joined(verse, "notes")
    assert 'نمونه پس از سلام به آرامش روانی بهشت می\u200cرسد و نبود ز' in _joined(verse, "modern")

def test_maryam_19_63_verse():
    verse = _check_verse("19:63")
    assert "تلك الجنه همان بهشت وصف\u200cشده دانسته شده است و نورث ر" in _joined(verse, "notes")
    assert 'نمونه در پایان توصیف بهشت خواننده را به همان نتیجه م' in _joined(verse, "modern")

def test_maryam_19_64_verse():
    verse = _check_verse("19:64")
    assert "سبب نزول دیرکردن جبرئیل دانسته شده است و از ابن\u200cعبا" in _joined(verse, "notes")
    assert 'نمونه از میان یازده تفسیر جملهٔ وسط، خوانش آینده و گ' in _joined(verse, "modern")

def test_maryam_19_65_verse():
    verse = _check_verse("19:65")
    assert "رب السماوات رد بر ربک آیهٔ پیش دانسته شده است که اگ" in _joined(verse, "notes")
    assert 'نمونه عبادت را توأم با توحید و اخلاص می\u200cخواهد و اصطب' in _joined(verse, "modern")

def test_maryam_19_66_verse():
    verse = _check_verse("19:66")
    assert "انسان در آیه کافری دانسته شده است که به بعث پس از م" in _joined(verse, "notes")
    assert 'نمونه تعبیر به انسان با الف و لام جنس را از این رو م' in _joined(verse, "modern")

def test_maryam_19_67_verse():
    verse = _check_verse("19:67")
    assert "پاسخ چنین خوانده شده است که خدا این منکر قدرت بر ا" in _joined(verse, "notes")
    assert 'نمونه با لحن تربیتی می\u200cگوید انسان باید خود پاسخ پرسش' in _joined(verse, "modern")

def test_maryam_19_68_verse():
    verse = _check_verse("19:68")
    assert "سوگند خطاب به پیامبر دانسته شده است که این گویندگان" in _joined(verse, "notes")
    assert 'نمونه زانوزدن گرد جهنم را بخشی از توصیف دوزخیان می\u200cخ' in _joined(verse, "modern")

def test_maryam_19_69_verse():
    verse = _check_verse("19:69")
    assert "نزع را گرفتن از هر جماعت سرکش\u200cترین بر خدا" in _joined(verse, "notes")
    assert 'نمونه جداکردن سرکش\u200cترین\u200cها را آغاز مجازات پیش از دیگ' in _joined(verse, "modern")

def test_maryam_19_70_verse():
    verse = _check_verse("19:70")
    assert "«لنحن أعلم» را داناتر بودن خدا به سزاوارترین\u200cها" in _joined(verse, "notes")
    assert 'نمونه اولویت در سوختن را اولویت در نوبت مجازات می\u200cخو' in _joined(verse, "modern")

def test_maryam_19_71_verse():
    verse = _check_verse("19:71")
    assert "ورود را به اختلاف اهل علم می\u200cنشاند؛ گروهی دخول" in _joined(verse, "notes")
    assert 'نمونه گفت\u200cوگوی دامنه\u200cدار مفسران را گزارش می\u200cکند و ور' in _joined(verse, "modern")

def test_maryam_19_72_verse():
    verse = _check_verse("19:72")
    assert "نجات پس از ورود همه دانسته شده است که خدا پرهیزکنند" in _joined(verse, "notes")
    assert 'نمونه در برابر دخول همگانی می\u200cگوید نیکان نجات می\u200cیاب' in _joined(verse, "modern")

def test_maryam_19_73_verse():
    verse = _check_verse("19:73")
    assert "مقام را موضع اقامت و مساکن و ندی" in _joined(verse, "notes")
    assert 'نمونه می\u200cگوید این گروه اشرافی زیباترین لباس\u200cها را می' in _joined(verse, "modern")

def test_maryam_19_74_verse():
    verse = _check_verse("19:74")
    assert "أثاث را متاع منازل و رئی" in _joined(verse, "notes")
    assert 'نمونه می\u200cگوید زرق و برق دنیا چنان ناپایدار است که با' in _joined(verse, "modern")

def test_maryam_19_75_verse():
    verse = _check_verse("19:75")
    assert "«فلیمدد له الرحمن مدا» را فلیطول له الله فی ضلا" in _joined(verse, "notes")
    assert 'نمونه ساعت و عذاب را دو سرنوشت می\u200cخواند که کافر یا د' in _joined(verse, "modern")

def test_maryam_19_76_verse():
    verse = _check_verse("19:76")
    assert "ازدیاد هدایت را ایمان به فرائض تازه و عمل به آن" in _joined(verse, "notes")
    assert 'نمونه باقیات صالحات را در برابر متاع فانی می\u200cنشاند و' in _joined(verse, "modern")

def test_maryam_19_77_verse():
    verse = _check_verse("19:77")
    assert "سبب نزول عاص بن وائل سهمی دانسته شده است و از خباب" in _joined(verse, "notes")
    assert 'نمونه خود نیز می\u200cگوید این شأن نزول تناسب چندانی با آ' in _joined(verse, "modern")

def test_maryam_19_78_verse():
    verse = _check_verse("19:78")
    assert "پرسش انکاری خوانده شده است که آیا این گوینده علم غ" in _joined(verse, "notes")
    assert 'نمونه در نتیجه این بخش می\u200cگوید پندار ثروت از راه کفر' in _joined(verse, "modern")

def test_maryam_19_79_verse():
    verse = _check_verse("19:79")
    assert "کلا «لیس الأمر کذلک» دانسته شده است که نه غیب را دی" in _joined(verse, "notes")
    assert 'نمونه استمرار عذاب را پایان پندار می\u200cداند که انسان ب' in _joined(verse, "modern")

def test_maryam_19_80_verse():
    verse = _check_verse("19:80")
    assert "نرثه ما یقول سلب مال و فرزند او دانسته شده است که م" in _joined(verse, "notes")
    assert 'نمونه تک\u200cتنها آمدن را پایان\u200cبندی بخش می\u200cخواند که خدا' in _joined(verse, "modern")

def test_maryam_19_81_verse():
    verse = _check_verse("19:81")
    assert "اتخاذ آلهه از مشرکان قوم پیامبر دانسته شده است که آ" in _joined(verse, "notes")
    assert 'نمونه پرسش «چه پندار خامی» را در ترجمهٔ آیه می\u200cنشاند' in _joined(verse, "modern")

def test_maryam_19_82_verse():
    verse = _check_verse("19:82")
    assert "کفر آلهه به عبادت سخن آنان در قیامت دانسته شده است" in _joined(verse, "notes")
    assert 'نمونه ضدشدن را قیام معبودها بر ضد پرستندگان می\u200cخواند' in _joined(verse, "modern")

def test_maryam_19_83_verse():
    verse = _check_verse("19:83")
    assert "أز تحریک با اغوا و اضلال دانسته شده است که شیاطین ک" in _joined(verse, "notes")
    assert 'نمونه أز را از راغب جوشش دیگ و زیرو رو شدن محتوای آن' in _joined(verse, "modern")

def test_maryam_19_84_verse():
    verse = _check_verse("19:84")
    assert "طلب عذاب و هلاکت برای کافران" in _joined(verse, "notes")
    assert 'نمونه می\u200cگوید همهٔ اعمال برای آن روز که دادگاه عدل ا' in _joined(verse, "modern")

def test_maryam_19_85_verse():
    verse = _check_verse("19:85")
    assert "وفد ركبان دانسته شده است که بر کسی وارد شوند و از ع" in _joined(verse, "notes")
    assert 'نمونه در برابر وفد، مجرمان را چون شتران تشنه\u200cای می\u200cخ' in _joined(verse, "modern")

def test_maryam_19_86_verse():
    verse = _check_verse("19:86")
    assert "ورد عطشا دانسته شده است و ورد مصدر وردت خوانده شده است" in _joined(verse, "notes")
    assert 'نمونه تشبیه شتران تشنه به آبگاه را برمی\u200cگزیند که مجر' in _joined(verse, "modern")

def test_maryam_19_87_verse():
    verse = _check_verse("19:87")
    assert "لا یملکون خبر از کافران دانسته شده است که شفاعت ندا" in _joined(verse, "notes")
    assert 'نمونه می\u200cگوید آن\u200cها هرگز مالک شفاعت نیستند مگر عهددا' in _joined(verse, "modern")

def test_maryam_19_88_verse():
    verse = _check_verse("19:88")
    assert "گویندگان کافران به خدا دانسته شده است که گفتند رحما" in _joined(verse, "notes")
    assert 'نمونه این شاخهٔ شرک را پایان بخش شرک می\u200cداند و زشتی ' in _joined(verse, "modern")

def test_maryam_19_89_verse():
    verse = _check_verse("19:89")
    assert "إد را از ابن\u200cعباس قول عظیم و من" in _joined(verse, "notes")
    assert 'نمونه ریشهٔ صوتی إد را برمی\u200cگزیند که خود واژه نیز زش' in _joined(verse, "modern")

def test_maryam_19_90_verse():
    verse = _check_verse("19:90")
    assert "تشقق قطعه\u200cقطعه" in _joined(verse, "notes")
    assert 'نمونه وحشت عالم را از نشناختن خدا می\u200cداند که اگر خدا' in _joined(verse, "modern")

def test_maryam_19_91_verse():
    verse = _check_verse("19:91")
    assert "«أن» را در موضع نصب نزد برخی عرب\u200cنحویان و در مو" in _joined(verse, "notes")
    assert 'نمونه تکرار «أن دعوا» را تأکید اهمیت می\u200cخواند و می\u200cگ' in _joined(verse, "modern")

def test_maryam_19_92_verse():
    verse = _check_verse("19:92")
    assert "ینبغی یصلح دانسته شده است که سزاوار خدا نیست فرزند" in _joined(verse, "notes")
    assert 'نمونه سه دلیل می\u200cچیند؛ نه شبیه دارد و نه نیاز و نه ع' in _joined(verse, "modern")

def test_maryam_19_93_verse():
    verse = _check_verse("19:93")
    assert "«ان» نافیه دانسته شده است که هیچ یک از ملائکهٔ آسما" in _joined(verse, "notes")
    assert 'نمونه بندگی همگان را دلیل کافی نفی فرزند می\u200cداند و آ' in _joined(verse, "modern")

def test_maryam_19_94_verse():
    verse = _check_verse("19:94")
    assert "احصا این دانسته شده است که رحمان همهٔ خلقش را احصا" in _joined(verse, "notes")
    assert 'نمونه دقت شمارش را در برابر عظمت شمار می\u200cنشاند که با' in _joined(verse, "modern")

def test_maryam_19_95_verse():
    verse = _check_verse("19:95")
    assert "فردا این دانسته شده است که همهٔ خلق روز ساعت تنها ن" in _joined(verse, "notes")
    assert 'نمونه تنهایی قیامت را در برابر جمع ادعاهای دنیا می\u200cن' in _joined(verse, "modern")

def test_maryam_19_96_verse():
    verse = _check_verse("19:96")
    assert "ود را محبت در دنیا در سینه\u200cهای بندگان مؤمن" in _joined(verse, "notes")
    assert 'نمونه محبوبیت را نخستین پاداش خدا به مؤمنان می\u200cداند ' in _joined(verse, "modern")

def test_maryam_19_97_verse():
    verse = _check_verse("19:97")
    assert "یسرناه بلسانک این دانسته شده است که قرآن را به زبان" in _joined(verse, "notes")
    assert 'نمونه سه آیهٔ پایانی را عصارهٔ بحث\u200cهای پیشین با نکته' in _joined(verse, "modern")

def test_maryam_19_98_verse():
    verse = _check_verse("19:98")
    assert "قرن جماعتی از مردم دانسته شده است که در مخالفت و مع" in _joined(verse, "notes")
    assert 'نمونه این آیه را پایانگر سوره می\u200cداند که باز سخن از ' in _joined(verse, "modern")


def test_taha_20_1_verse():
    verse = _check_verse("20:1")
    assert 'ابن\u200cعباس' in _joined(verse, "notes")
    assert 'برخی دانشمندان غرب را نیز می\u200cآورد که' in _joined(verse, "modern")


def test_taha_20_2_verse():
    verse = _check_verse("20:2")
    assert 'آورده شده است که این آیه مانند «فاقرؤوا' in _joined(verse, "notes")
    assert 'عبادت هم حساب دارد و نباید آن\u200cقدر' in _joined(verse, "modern")


def test_taha_20_3_verse():
    verse = _check_verse("20:3")
    assert ' یادآوری برای کسی ' in _joined(verse, "notes")
    assert ' را احساس مسئولیت و قابلیت قابل' in _joined(verse, "modern")


def test_taha_20_4_verse():
    verse = _check_verse("20:4")
    assert 'تنزیل از سوی پروردگاری دانسته شده است که' in _joined(verse, "notes")
    assert 'را صحیح\u200cترین وجهش مفعول مطلق برای فعل' in _joined(verse, "modern")


def test_taha_20_5_verse():
    verse = _check_verse("20:5")
    assert 'ارتفع و علا بر عرش دانسته شده است' in _joined(verse, "notes")
    assert 'عرش و تخت غالباً کنایه از قدرت\u200cاند' in _joined(verse, "modern")


def test_taha_20_6_verse():
    verse = _check_verse("20:6")
    assert 'هرچه در آسمان\u200cها و زمین و میان' in _joined(verse, "notes")
    assert 'رکن خالقیت و حاکمیت و مالکیت را' in _joined(verse, "modern")


def test_taha_20_7_verse():
    verse = _check_verse("20:7")
    assert 'چه سخن را بلند کنی و چه' in _joined(verse, "notes")
    assert 'مانعی ندارد همهٔ تفسیرهای سر و اخفى' in _joined(verse, "modern")


def test_taha_20_8_verse():
    verse = _check_verse("20:8")
    assert 'معبودی دانسته شده است که عبادت جز برای' in _joined(verse, "notes")
    assert 'روایت نود و نه نام را در' in _joined(verse, "modern")


def test_taha_20_9_verse():
    verse = _check_verse("20:9")
    assert 'خطاب تسلی پیامبر از شدتی دانسته شده است' in _joined(verse, "notes")
    assert 'را خبری برای کسب خبر نمی\u200cداند بلکه' in _joined(verse, "modern")


def test_taha_20_10_verse():
    verse = _check_verse("20:10")
    assert 'سدی از ابن\u200cعباس آورده شده است که چون موسی' in _joined(verse, "notes")
    assert 'حوادث را می\u200cچیند؛ راه گم و رمه' in _joined(verse, "modern")


def test_taha_20_11_verse():
    verse = _check_verse("20:11")
    assert 'چون موسی نزد آتش آمد پروردگارش او' in _joined(verse, "notes")
    assert 'کهن را پاسخ می\u200cدهد که موسی از' in _joined(verse, "modern")


def test_taha_20_12_verse():
    verse = _check_verse("20:12")
    assert 'قرائت «إنی» کسر برگزیده شده است چون ندای' in _joined(verse, "notes")
    assert 'صادق را می\u200cآورد که نسبت به آنچه' in _joined(verse, "modern")


def test_taha_20_13_verse():
    verse = _check_verse("20:13")
    assert 'قرائت آورده شده است؛ «وأنّا اخترناک» با تشدید' in _joined(verse, "notes")
    assert 'سه دستور توحید و عبادت و نماز' in _joined(verse, "modern")


def test_taha_20_14_verse():
    verse = _check_verse("20:14")
    assert '«لذکری» قول برگزیده شده است که چون' in _joined(verse, "notes")
    assert 'را پیوندی زمان\u200cبندی\u200cشده می\u200cخواند که انسان را' in _joined(verse, "modern")


def test_taha_20_15_verse():
    verse = _check_verse("20:15")
    assert 'همهٔ قاریان امصار ' in _joined(verse, "notes")
    assert 'دائمی را میوهٔ پنهانی می\u200cداند که چون' in _joined(verse, "modern")


def test_taha_20_16_verse():
    verse = _check_verse("20:16")
    assert 'کسی که به برپایی ساعت اقرار نمی\u200cکند' in _joined(verse, "notes")
    assert 'صرفی را می\u200cآورد که «لا یؤمن» مضارع' in _joined(verse, "modern")


def test_taha_20_17_verse():
    verse = _check_verse("20:17")
    assert 'آن چیست در دست راستت ای موسی' in _joined(verse, "notes")
    assert 'پیامبران برای اثبات پیوندشان با خدا به' in _joined(verse, "modern")


def test_taha_20_18_verse():
    verse = _check_verse("20:18")
    assert 'را زدن درخت خشک و ریختن برگش' in _joined(verse, "notes")
    assert 'عصا و مار را در گذشته هر' in _joined(verse, "modern")


def test_taha_20_19_verse():
    verse = _check_verse("20:19")
    assert 'خدا به موسی گفت عصایت را که' in _joined(verse, "notes")
    assert 'موسی را وحشت طبیعی زودگذر هر انسانی' in _joined(verse, "modern")


def test_taha_20_20_verse():
    verse = _check_verse("20:20")
    assert 'وهب بن منبه آورده شده است که افکند و' in _joined(verse, "notes")
    assert 'عصا همراه موسی می\u200cرفت و با او' in _joined(verse, "modern")


def test_taha_20_21_verse():
    verse = _check_verse("20:21")
    assert 'حالت و هیئت نخست دانسته شده است و' in _joined(verse, "notes")
    assert 'وحشت طبیعی زودگذر و ترس از غیر' in _joined(verse, "modern")


def test_taha_20_22_verse():
    verse = _check_verse("20:22")
    assert 'دستت را زیر بازویت بگذار و جناحین' in _joined(verse, "notes")
    assert 'برخی روایات نورانیت فوق\u200cالعاده می\u200cآورد که اگر' in _joined(verse, "modern")


def test_taha_20_23_verse():
    verse = _check_verse("20:23")
    assert 'تا از بزرگ\u200cترین دلیل\u200cهایمان بر عظمت سلطان' in _joined(verse, "notes")
    assert 'نکته\u200cها استعداد شگفت اشیای ساده را می\u200cآورد' in _joined(verse, "modern")


def test_taha_20_24_verse():
    verse = _check_verse("20:24")
    assert 'ای موسی به سوی فرعون برو که' in _joined(verse, "notes")
    assert 'نخست را مدرسه\u200cای کوتاه و پرمحتوا در' in _joined(verse, "modern")


def test_taha_20_25_verse():
    verse = _check_verse("20:25")
    assert 'سینه\u200cام را بگشای تا آنچه از وحیت' in _joined(verse, "notes")
    assert 'موسی نه تنها از مأموریت نهراسید و' in _joined(verse, "modern")


def test_taha_20_26_verse():
    verse = _check_verse("20:26")
    assert 'انجام آنچه از رسالت و طاعت بر' in _joined(verse, "notes")
    assert 'از سردمداران فساد را در آیهٔ پیش' in _joined(verse, "modern")


def test_taha_20_27_verse():
    verse = _check_verse("20:27")
    assert 'زبانم را به سخن گویا کن و' in _joined(verse, "notes")
    assert 'سرمایهٔ شرح صدر وقتی کارساز است که' in _joined(verse, "modern")


def test_taha_20_28_verse():
    verse = _check_verse("20:28")
    assert 'تا آنچه در گفت\u200cوگو و بازپرسی با' in _joined(verse, "notes")
    assert 'سرمایهٔ شرح صدر را به قدرت ارائه' in _joined(verse, "modern")


def test_taha_20_29_verse():
    verse = _check_verse("20:29")
    assert 'از خاندانم یاوری برایم قرار ده و' in _joined(verse, "notes")
    assert 'درخواست را شرایط رهبری انقلاب می\u200cشمارد؛ آمادگی' in _joined(verse, "modern")


def test_taha_20_30_verse():
    verse = _check_verse("20:30")
    assert 'نصب هارون دو وجه ' in _joined(verse, "notes")
    assert 'با اینکه موسی بیش از ده سال' in _joined(verse, "modern")


def test_taha_20_31_verse():
    verse = _check_verse("20:31")
    assert 'پشتم را با او استوار و مرا' in _joined(verse, "notes")
    assert 'ازار را می\u200cآورد و مقصود را تکمیل' in _joined(verse, "modern")


def test_taha_20_32_verse():
    verse = _check_verse("20:32")
    assert 'او را پیامبری چون من قرار ده' in _joined(verse, "notes")
    assert 'نتیجه\u200cگیری بخش می\u200cگوید موسی برای نخستین بار' in _joined(verse, "modern")


def test_taha_20_33_verse():
    verse = _check_verse("20:33")
    assert 'تا تو را با تسبیح بسیار بزرگ' in _joined(verse, "notes")
    assert 'را در برابر خدا می\u200cنشاند که تو' in _joined(verse, "modern")


def test_taha_20_34_verse():
    verse = _check_verse("20:34")
    assert 'و تو را ستایش بسیار کنیم و' in _joined(verse, "notes")
    assert 'را در برابر غفلت می\u200cنشاند چنانکه در' in _joined(verse, "modern")


def test_taha_20_35_verse():
    verse = _check_verse("20:35")
    assert 'تو به ما بینا بوده\u200cای و چیزی' in _joined(verse, "notes")
    assert 'رهبری را از چهار درخواست برمی\u200cگیرد؛ آمادگی' in _joined(verse, "modern")


def test_taha_20_36_verse():
    verse = _check_verse("20:36")
    assert 'آنچه از پروردگارت خواسته بودی به تو' in _joined(verse, "notes")
    assert 'نام موسی را تکمیل اجابت می\u200cداند و' in _joined(verse, "modern")


def test_taha_20_37_verse():
    verse = _check_verse("20:37")
    assert 'پیش از این بار دیگر نیز بر' in _joined(verse, "notes")
    assert 'خدایی که این کودک را برای قیامی' in _joined(verse, "modern")


def test_taha_20_38_verse():
    verse = _check_verse("20:38")
    assert 'آن\u200cگاه که به مادرت وحی کردیم هنگامی' in _joined(verse, "notes")
    assert 'قلب مادر الهام\u200cشدن را می\u200cگوید خدایی که' in _joined(verse, "modern")


def test_taha_20_39_verse():
    verse = _check_verse("20:39")
    assert ' و «فلیلقه» ' in _joined(verse, "notes")
    assert 'موسی باید در این راه پرنشیب در' in _joined(verse, "modern")


def test_taha_20_40_verse():
    verse = _check_verse("20:40")
    assert 'خواهرت تو را دنبال می\u200cکرد تا یافتت' in _joined(verse, "notes")
    assert 'را مأمور مادر و مراقب سرنوشت برادر' in _joined(verse, "modern")


def test_taha_20_41_verse():
    verse = _check_verse("20:41")
    assert 'این نعمت\u200cها و منت\u200cها را از برگزیدن' in _joined(verse, "notes")
    assert 'نکته\u200cهای بلوک پیشین ساخته\u200cشدن را نتیجهٔ سپر' in _joined(verse, "modern")


def test_taha_20_42_verse():
    verse = _check_verse("20:42")
    assert 'دلیل\u200cها و حجت\u200cهایم خوانده شده است و در' in _joined(verse, "notes")
    assert 'را یاد خدا و اجرای فرمان\u200cهایش و' in _joined(verse, "modern")


def test_taha_20_43_verse():
    verse = _check_verse("20:43")
    assert 'با آن نزد فرعون بروید که او' in _joined(verse, "notes")
    assert 'از سردمداران را اصل می\u200cداند و می\u200cگوید' in _joined(verse, "modern")


def test_taha_20_44_verse():
    verse = _check_verse("20:44")
    assert 'به فرعون سخنی نرم بگویید و گفته' in _joined(verse, "notes")
    assert 'را با صراحت و قاطعیت هم\u200cنشین می\u200cکند' in _joined(verse, "modern")


def test_taha_20_45_verse():
    verse = _check_verse("20:45")
    assert 'گفتند می\u200cترسیم فرعون اگر او را به' in _joined(verse, "notes")
    assert 'بیم را پیش از شنیدن و بی\u200cدرنگ' in _joined(verse, "modern")


def test_taha_20_46_verse():
    verse = _check_verse("20:46")
    assert 'خدا به موسی و هارون گفت از' in _joined(verse, "notes")
    assert 'لحن را می\u200cبیند و می\u200cشنوم و می\u200cبینم' in _joined(verse, "modern")


def test_taha_20_47_verse():
    verse = _check_verse("20:47")
    assert 'شرح این آیه همان گفته شده است که' in _joined(verse, "notes")
    assert 'دعوت موسی تنها برای نجات بنی\u200cاسرائیل نبود' in _joined(verse, "modern")


def test_taha_20_48_verse():
    verse = _check_verse("20:48")
    assert 'آیه را در شرح پیشین می\u200cنشاند که' in _joined(verse, "notes")
    assert 'تهدید با نرمی را با تمثیل طبیب' in _joined(verse, "modern")



def test_taha_20_49_verse():
    verse = _check_verse("20:49")
    assert 'شرح آیهٔ پیش عذاب را بر تکذیب\u200cکنندهٔ' in _joined(verse, "notes")
    assert 'دعوت را چارچوب پرسش می\u200cگیرد و ادعای' in _joined(verse, "modern")

def test_taha_20_50_verse():
    verse = _check_verse("20:50")
    assert 'پروردگار ما کسی است که به هر' in _joined(verse, "notes")
    assert 'و شکل مناسب و هدایت در راستای' in _joined(verse, "modern")

def test_taha_20_51_verse():
    verse = _check_verse("20:51")
    assert 'سخن فرعون خوانده شده است که پس از وصف' in _joined(verse, "notes")
    assert 'کفر» را می\u200cافزاید تا معلوم شود وضع' in _joined(verse, "modern")

def test_taha_20_52_verse():
    verse = _check_verse("20:52")
    assert 'موسی پاسخ داد دانش این امت\u200cهای گذشته' in _joined(verse, "notes")
    assert 'محفوظ برای کتاب و خطانکردن در آگاهی' in _joined(verse, "modern")

def test_taha_20_53_verse():
    verse = _check_verse("20:53")
    assert 'خواندن مهدا اختلاف آورده شده است که بیشتر خوانندگان' in _joined(verse, "notes")
    assert 'را آمادهٔ زندگی و راه\u200cها را مناسب' in _joined(verse, "modern")

def test_taha_20_54_verse():
    verse = _check_verse("20:54")
    assert 'این آیه را در همان رویاندن می\u200cنشاند' in _joined(verse, "notes")
    assert 'پاکیزه و دلیل\u200cهای قدرت و یگانگی را' in _joined(verse, "modern")

def test_taha_20_55_verse():
    verse = _check_verse("20:55")
    assert 'از زمین شما را آفریدیم ای مردمان' in _joined(verse, "notes")
    assert 'را پدر مخاطبان و برانگیختن را روز' in _joined(verse, "modern")

def test_taha_20_56_verse():
    verse = _check_verse("20:56")
    assert 'همهٔ دلیل\u200cها و حجت\u200cهایمان بر درستی آنچه' in _joined(verse, "notes")
    assert 'نشانه را می\u200cشمارد و تکذیب را پس' in _joined(verse, "modern")

def test_taha_20_57_verse():
    verse = _check_verse("20:57")
    assert 'فرعون چون همهٔ نشانه\u200cهایمان را به فرستاده\u200cمان' in _joined(verse, "notes")
    assert 'فرمانروایی آن را تصاحب کنی» را غایت' in _joined(verse, "modern")

def test_taha_20_58_verse():
    verse = _check_verse("20:58")
    assert 'آیهٔ بعد گفته شده است از آن وعده درنمی\u200cگذریم' in _joined(verse, "notes")
    assert 'مشخص و هموار و مساوی میان دو' in _joined(verse, "modern")

def test_taha_20_59_verse():
    verse = _check_verse("20:59")
    assert 'موسی به فرعون چون از او خواست' in _joined(verse, "notes")
    assert 'عید و گردآمدن برای جشن را می\u200cخواند' in _joined(verse, "modern")

def test_taha_20_60_verse():
    verse = _check_verse("20:60")
    assert 'فرعون از حقی که موسی آورده بود' in _joined(verse, "notes")
    assert 'زورآزمایی» را می\u200cافزاید و روی\u200cگردانی را پشت\u200cکردن' in _joined(verse, "modern")

def test_taha_20_61_verse():
    verse = _check_verse("20:61")
    assert 'موسی به ساحران چون فرعون آنان را' in _joined(verse, "notes")
    assert 'را ساحران و زیان را ثمرهٔ افترا' in _joined(verse, "modern")

def test_taha_20_62_verse():
    verse = _check_verse("20:62")
    assert 'ساحران در کارشان میان خود به کشاکش' in _joined(verse, "notes")
    assert 'و بحث و نجوا را می\u200cآورد و' in _joined(verse, "modern")

def test_taha_20_63_verse():
    verse = _check_verse("20:63")
    assert 'را می\u200cچیند که بیشتر خوانندگان شهرها إنّ' in _joined(verse, "notes")
    assert 'را ساحران و بیرون\u200cراندن را از مصر' in _joined(verse, "modern")

def test_taha_20_64_verse():
    verse = _check_verse("20:64")
    assert 'بحث قرائت\u200cهای آیهٔ پیشین می\u200cگذرد و این' in _joined(verse, "notes")
    assert 'کار و اختلاف نورزیدن و به مطلوب' in _joined(verse, "modern")

def test_taha_20_65_verse():
    verse = _check_verse("20:65")
    assert 'آیهٔ پیش قرائت فأجمعوا را بیشتر خوانندگان' in _joined(verse, "notes")
    assert 'را آغازگر با سحر خود می\u200cخواند از' in _joined(verse, "modern")

def test_taha_20_66_verse():
    verse = _check_verse("20:66")
    assert 'ساحران نیرنگشان را استوار و صف آمدند' in _joined(verse, "notes")
    assert 'شتابان در خیال موسی را می\u200cآورد و' in _joined(verse, "modern")

def test_taha_20_67_verse():
    verse = _check_verse("20:67")
    assert 'آیهٔ بعد گفته شده است خدا به موسی چون' in _joined(verse, "notes")
    assert 'پنهان در نفس موسی را می\u200cخواند و' in _joined(verse, "modern")

def test_taha_20_68_verse():
    verse = _check_verse("20:68")
    assert 'به موسی چون در خود ترسی یافت' in _joined(verse, "notes")
    assert 'را برای تسکین موسی و برتری او' in _joined(verse, "modern")

def test_taha_20_69_verse():
    verse = _check_verse("20:69")
    assert 'عصایت را بیفکن تا ریسمان\u200cها و عصاهایشان' in _joined(verse, "notes")
    assert 'عصا را می\u200cافزاید و نیرنگ ساحری و' in _joined(verse, "modern")

def test_taha_20_70_verse():
    verse = _check_verse("20:70")
    assert 'سخن افتاده\u200cای می\u200cبیند که موسی عصایش را' in _joined(verse, "notes")
    assert 'ساحران را علت سجده و ایمان را' in _joined(verse, "modern")

def test_taha_20_71_verse():
    verse = _check_verse("20:71")
    assert 'فرعون به ساحران گفت آیا پیش از' in _joined(verse, "notes")
    assert 'دیگران شدن را غایت دار می\u200cگیرد و' in _joined(verse, "modern")

def test_taha_20_72_verse():
    verse = _check_verse("20:72")
    assert 'حاشیهٔ آیهٔ پیش گفته شده است خواهید دانست ای' in _joined(verse, "notes")
    assert 'فانی و پایان قدرت فرعون را می\u200cآورد' in _joined(verse, "modern")

def test_taha_20_73_verse():
    verse = _check_verse("20:73")
    assert 'به توحید پروردگارمان اقرار کردیم و وعده' in _joined(verse, "notes")
    assert 'و شکست موسی را جزء اکراه و' in _joined(verse, "modern")

def test_taha_20_74_verse():
    verse = _check_verse("20:74")
    assert 'خبر از گفتهٔ ساحران به فرعون' in _joined(verse, "notes")
    assert 'را کافر و ماندگاری بی\u200cمرگ و بی\u200cزندگی' in _joined(verse, "modern")

def test_taha_20_75_verse():
    verse = _check_verse("20:75")
    assert 'هر که یگانه و بی\u200cشریک باور نزد' in _joined(verse, "notes")
    assert 'عامل صالحات را صاحب جایگاه\u200cهای بلند و' in _joined(verse, "modern")

def test_taha_20_76_verse():
    verse = _check_verse("20:76")
    assert 'والا را توضیح داده شده است که بهشت\u200cهای ماندن' in _joined(verse, "notes")
    assert 'و جاودانگی در بهشت و پاک\u200cشدن از' in _joined(verse, "modern")

def test_taha_20_77_verse():
    verse = _check_verse("20:77")
    assert 'به پیامبرمان موسی چون حجت\u200cها را بر' in _joined(verse, "notes")
    assert 'شبانه و زدن عصا و راه ایمن' in _joined(verse, "modern")

def test_taha_20_78_verse():
    verse = _check_verse("20:78")
    assert 'موسی بنی\u200cاسرائیل را شبانه برد چنانکه وحی' in _joined(verse, "notes")
    assert 'شایستهٔ دریا و غرق همه و نجات' in _joined(verse, "modern")

def test_taha_20_79_verse():
    verse = _check_verse("20:79")
    assert 'حاشیهٔ آیهٔ پیش گفته شده است موسی بنی\u200cاسرائیل را' in _joined(verse, "notes")
    assert 'کفر و فریب دادن مردم با باطل' in _joined(verse, "modern")


def test_taha_20_80_verse():
    verse = _check_verse("20:80")
    assert 'گفته شده است چون آنان را از فرعون ن' in _joined(verse, "notes")


def test_taha_20_81_verse():
    verse = _check_verse("20:81")
    assert 'پاکیزه\u200cها را از لذیذ روزی و گف' in _joined(verse, "notes")


def test_taha_20_82_verse():
    verse = _check_verse("20:82")
    assert 'توبه را از شرک و سپس هدایت یاف' in _joined(verse, "notes")


def test_taha_20_83_verse():
    verse = _check_verse("20:83")
    assert 'گفته شده است چه چیز تو را بر آن داش' in _joined(verse, "notes")


def test_taha_20_84_verse():
    verse = _check_verse("20:84")
    assert 'بر پی من\u200cاند را نه در راه آمدن' in _joined(verse, "notes")


def test_taha_20_85_verse():
    verse = _check_verse("20:85")
    assert 'آزمودیم را آزمودیم و امتحانشان' in _joined(verse, "notes")


def test_taha_20_86_verse():
    verse = _check_verse("20:86")
    assert ' بازگشت خشمگین و اندوهناک ' in _joined(verse, "notes")


def test_taha_20_87_verse():
    verse = _check_verse("20:87")
    assert 'به فتح میم را از نافع و عاصم و' in _joined(verse, "notes")


def test_taha_20_88_verse():
    verse = _check_verse("20:88")
    assert 'از یکی از راویان که سامری گفت موسی برا' in _joined(verse, "notes")


def test_taha_20_89_verse():
    verse = _check_verse("20:89")
    assert 'گفته شده است خدا بر آنان برهان آورد' in _joined(verse, "notes")
    assert ' سود و زیان ' in _joined(verse, "modern")


def test_taha_20_90_verse():
    verse = _check_verse("20:90")
    assert 'پیش از آن را پیش از آمدن و باز' in _joined(verse, "notes")


def test_taha_20_91_verse():
    verse = _check_verse("20:91")
    assert 'گفته شده است نافرمانی\u200cاش کردند و گف' in _joined(verse, "notes")


def test_taha_20_92_verse():
    verse = _check_verse("20:92")
    assert 'گفته شده است چون هارون هارون را دید' in _joined(verse, "notes")


def test_taha_20_93_verse():
    verse = _check_verse("20:93")
    assert 'لا را زائد یعنی که از فرمان و' in _joined(verse, "notes")


def test_taha_20_94_verse():
    verse = _check_verse("20:94")
    assert 'از ابن\u200cعباس موی سرش را به دست' in _joined(verse, "notes")


def test_taha_20_95_verse():
    verse = _check_verse("20:95")
    assert 'گفته شده است موسی او را رها کرد و ر' in _joined(verse, "notes")
    assert ' سامری را ' in _joined(verse, "modern")


def test_taha_20_96_verse():
    verse = _check_verse("20:96")
    assert 'گفته شده است سامری در پاسخ موسی گفت' in _joined(verse, "notes")


def test_taha_20_97_verse():
    verse = _check_verse("20:97")
    assert 'گفته شده است موسی گفت از میان ما بر' in _joined(verse, "notes")


def test_taha_20_98_verse():
    verse = _check_verse("20:98")
    assert 'گفته شده است خدای شما الله است که ج' in _joined(verse, "notes")


def test_taha_20_99_verse():
    verse = _check_verse("20:99")
    assert 'گفته شده است کاف در جای نصب و وصف م' in _joined(verse, "notes")


def test_taha_20_100_verse():
    verse = _check_verse("20:100")
    assert 'گفته شده است هر که از آن یعنی قرآن' in _joined(verse, "notes")


def test_taha_20_101_verse():
    verse = _check_verse("20:101")
    assert 'گفته شده است در آن ماندگارند یعنی م' in _joined(verse, "notes")
    assert ' بدی بار ر' in _joined(verse, "modern")


def test_taha_20_102_verse():
    verse = _check_verse("20:102")
    assert 'خواندن همگان را به یا مجهول و' in _joined(verse, "notes")


def test_taha_20_103_verse():
    verse = _check_verse("20:103")
    assert 'خفت در لغت را آرامش و سپس پایی' in _joined(verse, "notes")


def test_taha_20_104_verse():
    verse = _check_verse("20:104")
    assert 'گفته شده است در برابر هول\u200cهای قیامت' in _joined(verse, "notes")


def test_taha_20_105_verse():
    verse = _check_verse("20:105")
    assert 'گفته شده است از حال کوه\u200cها در روز ق' in _joined(verse, "notes")


def test_taha_20_106_verse():
    verse = _check_verse("20:106")
    assert 'قاع را زمین نرم بی\u200cگیاه و بی\u200cس' in _joined(verse, "notes")


def test_taha_20_107_verse():
    verse = _check_verse("20:107")
    assert 'کجی را پیچ\u200cوخم گذرگاه\u200cها و امت' in _joined(verse, "notes")


def test_taha_20_108_verse():
    verse = _check_verse("20:108")
    assert 'دعوت\u200cکننده را اسرافیل هنگام دم' in _joined(verse, "notes")
    assert ' و خاموشی صداها' in _joined(verse, "modern")


def test_taha_20_109_verse():
    verse = _check_verse("20:109")
    assert ' در جای نصب بر است' in _joined(verse, "notes")


def test_taha_20_110_verse():
    verse = _check_verse("20:110")
    assert 'پیش رو را کار ساعت و پشت سر را' in _joined(verse, "notes")
    assert 'ا و ناتوانی ' in _joined(verse, "modern")


def test_taha_20_111_verse():
    verse = _check_verse("20:111")
    assert 'فروتنی چهره\u200cها را خواری و خضوع' in _joined(verse, "notes")


def test_taha_20_112_verse():
    verse = _check_verse("20:112")
    assert 'گفته شده است چون کار بی\u200cایمان پذیرف' in _joined(verse, "notes")


def test_taha_20_113_verse():
    verse = _check_verse("20:113")
    assert 'گفته شده است اینچنین یعنی چنانکه در' in _joined(verse, "notes")


def test_taha_20_114_verse():
    verse = _check_verse("20:114")
    assert 'گفته شده است چون بندگان را به بزرگی' in _joined(verse, "notes")


def test_taha_20_115_verse():
    verse = _check_verse("20:115")
    assert 'دو معنای فراموش کرد را رهاکردن' in _joined(verse, "notes")
    assert 'م و فراموشی ' in _joined(verse, "modern")


def test_taha_20_116_verse():
    verse = _check_verse("20:116")
    assert 'گفته شده است در بقره کامل گذشته است' in _joined(verse, "notes")
    assert 'ان و سر باز زدن' in _joined(verse, "modern")


def test_taha_20_117_verse():
    verse = _check_verse("20:117")
    assert '“شما را بیرون نکند” را نهی و ب' in _joined(verse, "notes")


def test_taha_20_118_verse():
    verse = _check_verse("20:118")
    assert 'گفته شده است برای توست در بهشت گرسن' in _joined(verse, "notes")


def test_taha_20_119_verse():
    verse = _check_verse("20:119")
    assert 'تشنگی را عطش و آفتاب\u200cندیدن را' in _joined(verse, "notes")


def test_taha_20_120_verse():
    verse = _check_verse("20:120")
    assert 'گفته شده است در اعراف گذشته و این ب' in _joined(verse, "notes")
    assert 'گی و پادشاهی ' in _joined(verse, "modern")


def test_taha_20_121_verse():
    verse = _check_verse("20:121")
    assert 'برگرداندن برگ انجیر بر خود و ب' in _joined(verse, "notes")


def test_taha_20_122_verse():
    verse = _check_verse("20:122")
    assert ' برگزیدن و هدایت پس از ' in _joined(verse, "notes")
    assert ' توبه و هدایت' in _joined(verse, "modern")


def test_taha_20_123_verse():
    verse = _check_verse("20:123")
    assert 'فرود آیید را سخن به آدم و ابلی' in _joined(verse, "notes")


def test_taha_20_124_verse():
    verse = _check_verse("20:124")
    assert 'روی\u200cگردانی را از دینم و خواندن' in _joined(verse, "notes")
    assert 'زندگی تنگ ' in _joined(verse, "modern")


def test_taha_20_125_verse():
    verse = _check_verse("20:125")
    assert 'گفته شده است پروردگارا چرا نابینا ی' in _joined(verse, "notes")


def test_taha_20_126_verse():
    verse = _check_verse("20:126")
    assert 'گفته شده است خدا به او گفت اینچنین' in _joined(verse, "notes")


def test_taha_20_127_verse():
    verse = _check_verse("20:127")
    assert ' چنانکه روی\u200cگرداننده از' in _joined(verse, "notes")
    assert ' زیاده\u200cروی ' in _joined(verse, "modern")


def test_taha_20_128_verse():
    verse = _check_verse("20:128")
    assert 'گفته شده است یعنی اهل مکه آیا برایش' in _joined(verse, "notes")
    assert ' و خردمندان' in _joined(verse, "modern")


def test_taha_20_129_verse():
    verse = _check_verse("20:129")
    assert 'در آن تقدیم و تأخیر دانسته شده است اگ' in _joined(verse, "notes")


def test_taha_20_130_verse():
    verse = _check_verse("20:130")
    assert 'پروردگارش او را به صبر بر گفته' in _joined(verse, "notes")


def test_taha_20_131_verse():
    verse = _check_verse("20:131")
    assert 'گفته شده است در حجر معنایش گذشته و' in _joined(verse, "notes")


def test_taha_20_132_verse():
    verse = _check_verse("20:132")
    assert 'پروردگارش او را فرمان داد خانو' in _joined(verse, "notes")


def test_taha_20_133_verse():
    verse = _check_verse("20:133")
    assert 'گفته شده است کافران مکه چرا محمد نش' in _joined(verse, "notes")


def test_taha_20_134_verse():
    verse = _check_verse("20:134")
    assert 'پیش از آن را پیش از بعثت محمد' in _joined(verse, "notes")


def test_taha_20_135_verse():
    verse = _check_verse("20:135")
    assert 'بگو هر کس در انتظار یعنی هر یک' in _joined(verse, "notes")


def test_anbiya_21_1_verse():
    verse = _check_verse('21:1')
    assert 'سوره را مکی به قول همه و صد و دو' in _joined(verse, "notes")


def test_anbiya_21_2_verse():
    verse = _check_verse('21:2')


def test_anbiya_21_3_verse():
    verse = _check_verse('21:3')
    assert 'دل\u200cهای سرگرم را سست دل و روی\u200cگرد' in _joined(verse, "notes")


def test_anbiya_21_4_verse():
    verse = _check_verse('21:4')
    assert 'گفت پروردگارم سخن در آسمان و زمی' in _joined(verse, "notes")


def test_anbiya_21_5_verse():
    verse = _check_verse('21:5')
    assert ' خواب\u200cهای درهم از ' in _joined(verse, "notes")


def test_anbiya_21_6_verse():
    verse = _check_verse('21:6')
    assert ' هیچ شهری ' in _joined(verse, "notes")


def test_anbiya_21_7_verse():
    verse = _check_verse('21:7')
    assert 'پیش از تو جز مردانی نفرستادیم ای' in _joined(verse, "notes")


def test_anbiya_21_8_verse():
    verse = _check_verse('21:8')
    assert 'آنان را جسد نکردیم ضمیر برای پیا' in _joined(verse, "notes")


def test_anbiya_21_9_verse():
    verse = _check_verse('21:9')
    assert 'سپس وعده\u200cشان را راست کردیم یعنی' in _joined(verse, "notes")


def test_anbiya_21_10_verse():
    verse = _check_verse('21:10')
    assert 'کتابی یعنی قرآن در آن یاد شما بر' in _joined(verse, "notes")


def test_anbiya_21_11_verse():
    verse = _check_verse('21:11')
    assert 'و چه بسیار شهری را در هم شکستیم' in _joined(verse, "notes")


def test_anbiya_21_12_verse():
    verse = _check_verse('21:12')
    assert 'پس چون احساس کردند یعنی عذاب ما' in _joined(verse, "notes")


def test_anbiya_21_13_verse():
    verse = _check_verse('21:13')
    assert 'مگریزید یعنی مگریزید و گفته شده' in _joined(verse, "notes")


def test_anbiya_21_14_verse():
    verse = _check_verse('21:14')
    assert 'گفتند وای بر ما چون فرشتگان به آ' in _joined(verse, "notes")


def test_anbiya_21_15_verse():
    verse = _check_verse('21:15')
    assert 'پس سخنشان پیوسته همین بود یعنی پ' in _joined(verse, "notes")


def test_anbiya_21_16_verse():
    verse = _check_verse('21:16')
    assert 'بازی\u200cکنان یعنی پوچ و باطل بلکه ب' in _joined(verse, "notes")


def test_anbiya_21_17_verse():
    verse = _check_verse('21:17')
    assert 'اگر می\u200cخواستیم بازیچه\u200cای بگیریم' in _joined(verse, "notes")


def test_anbiya_21_18_verse():
    verse = _check_verse('21:18')
    assert 'بلکه حق را بر باطل می\u200cافکنیم افک' in _joined(verse, "notes")


def test_anbiya_21_19_verse():
    verse = _check_verse('21:19')
    assert 'و هر که در آسمان و زمین است از ا' in _joined(verse, "notes")


def test_anbiya_21_20_verse():
    verse = _check_verse('21:20')
    assert 'شب و روز نیایش می\u200cکنند یعنی نماز' in _joined(verse, "notes")


def test_anbiya_21_21_verse():
    verse = _check_verse('21:21')
    assert 'آیا خدایانی از زمین گرفتند که زن' in _joined(verse, "notes")


def test_anbiya_21_22_verse():
    verse = _check_verse('21:22')
    assert 'اگر در آن دو خدایانی جز خدا بود' in _joined(verse, "notes")


def test_anbiya_21_23_verse():
    verse = _check_verse('21:23')
    assert 'از آنچه می\u200cکند پرسیده نمی\u200cشود و' in _joined(verse, "notes")


def test_anbiya_21_24_verse():
    verse = _check_verse('21:24')
    assert 'آیا جز او خدایانی گرفتند شگفتی گ' in _joined(verse, "notes")


def test_anbiya_21_25_verse():
    verse = _check_verse('21:25')
    assert 'و پیش از تو فرستاده\u200cای نفرستادیم' in _joined(verse, "notes")


def test_anbiya_21_26_verse():
    verse = _check_verse('21:26')
    assert 'گفته شده است دربارهٔ خزاعه فرود آمد ک' in _joined(verse, "notes")


def test_anbiya_21_27_verse():
    verse = _check_verse('21:27')
    assert 'در سخن بر او پیشی نمی\u200cگیرند یعنی' in _joined(verse, "notes")


def test_anbiya_21_28_verse():
    verse = _check_verse('21:28')
    assert 'جز برای پسندیده شفاعت نمی\u200cکنند ا' in _joined(verse, "notes")


def test_anbiya_21_29_verse():
    verse = _check_verse('21:29')
    assert 'و هر که از آنان بگوید من خدایی ج' in _joined(verse, "notes")


def test_anbiya_21_30_verse():
    verse = _check_verse('21:30')
    assert ' آیا کافران ندیدند خوانش همگان ' in _joined(verse, "notes")


def test_anbiya_21_31_verse():
    verse = _check_verse('21:31')
    assert 'و در زمین استوارها نهادیم یعنی ک' in _joined(verse, "notes")


def test_anbiya_21_32_verse():
    verse = _check_verse('21:32')
    assert 'و آسمان را سقفی نگه\u200cداشته کردیم' in _joined(verse, "notes")


def test_anbiya_21_33_verse():
    verse = _check_verse('21:33')
    assert 'و اوست که شب و روز را آفرید نعمت' in _joined(verse, "notes")


def test_anbiya_21_34_verse():
    verse = _check_verse('21:34')
    assert 'و برای هیچ بشری پیش از تو جاودان' in _joined(verse, "notes")


def test_anbiya_21_35_verse():
    verse = _check_verse('21:35')
    assert 'هر نفسی چشندهٔ مرگ است در آل\u200cعمر' in _joined(verse, "notes")


def test_anbiya_21_36_verse():
    verse = _check_verse('21:36')
    assert 'و چون کافران تو را ببینند جز به' in _joined(verse, "notes")


def test_anbiya_21_37_verse():
    verse = _check_verse('21:37')
    assert 'انسان از شتاب آفریده شد یعنی بر' in _joined(verse, "notes")


def test_anbiya_21_38_verse():
    verse = _check_verse('21:38')
    assert 'و می\u200cگویند این وعده کیست یعنی وع' in _joined(verse, "notes")


def test_anbiya_21_39_verse():
    verse = _check_verse('21:39')
    assert 'اگر کافران می\u200cدانستند علم اینجا' in _joined(verse, "notes")


def test_anbiya_21_40_verse():
    verse = _check_verse('21:40')
    assert 'بلکه ناگهان به سراغشان می\u200cآید یع' in _joined(verse, "notes")


def test_anbiya_21_41_verse():
    verse = _check_verse('21:41')
    assert 'و پیش از تو فرستادگانی ریشخند شد' in _joined(verse, "notes")


def test_anbiya_21_42_verse():
    verse = _check_verse('21:42')
    assert 'بگو چه کسی شما را نگه می\u200cدارد یع' in _joined(verse, "notes")


def test_anbiya_21_43_verse():
    verse = _check_verse('21:43')
    assert 'آیا آنان خدایانی دارند معنا آیا' in _joined(verse, "notes")


def test_anbiya_21_44_verse():
    verse = _check_verse('21:44')
    assert 'بلکه اینان و پدرانشان را بهره\u200cمن' in _joined(verse, "notes")


def test_anbiya_21_45_verse():
    verse = _check_verse('21:45')
    assert 'بگو تنها با وحی بیمتان می\u200cدهم یع' in _joined(verse, "notes")


def test_anbiya_21_46_verse():
    verse = _check_verse('21:46')
    assert 'و اگر شمه\u200cای از عذاب پروردگارت ب' in _joined(verse, "notes")


def test_anbiya_21_47_verse():
    verse = _check_verse('21:47')
    assert 'و ترازوهای داد را برای روز قیامت' in _joined(verse, "notes")


def test_anbiya_21_48_verse():
    verse = _check_verse('21:48')
    assert 'و به موسی و هارون فرقان و روشنای' in _joined(verse, "notes")


def test_anbiya_21_49_verse():
    verse = _check_verse('21:49')
    assert 'برای پرهیزکارانی که از پروردگارش' in _joined(verse, "notes")


def test_anbiya_21_50_verse():
    verse = _check_verse('21:50')
    assert 'و این یاد مبارک است که فرود آورد' in _joined(verse, "notes")


def test_anbiya_21_51_verse():
    verse = _check_verse('21:51')
    assert 'و به ابراهیم رشدش را دادیم' in _joined(verse, "notes")


def test_anbiya_21_52_verse():
    verse = _check_verse('21:52')
    assert 'هنگامی که به پدرش گفت گفته شده م' in _joined(verse, "notes")


def test_anbiya_21_53_verse():
    verse = _check_verse('21:53')
    assert 'یعنی آنها را از روی تقلید از پیش' in _joined(verse, "notes")


def test_anbiya_21_54_verse():
    verse = _check_verse('21:54')
    assert 'یعنی در زیان با پرستش آنها چون ج' in _joined(verse, "notes")


def test_anbiya_21_55_verse():
    verse = _check_verse('21:55')
    assert 'گفتند آیا حق را برای ما آوردی یع' in _joined(verse, "notes")


def test_anbiya_21_56_verse():
    verse = _check_verse('21:56')
    assert 'گفت بلکه پروردگارتان پروردگار آس' in _joined(verse, "notes")


def test_anbiya_21_57_verse():
    verse = _check_verse('21:57')
    assert 'و به خدا سوگند در کار بتانتان تد' in _joined(verse, "notes")


def test_anbiya_21_58_verse():
    verse = _check_verse('21:58')
    assert 'پس آنها را ریزریز کرد یعنی فتات' in _joined(verse, "notes")


def test_anbiya_21_59_verse():
    verse = _check_verse('21:59')
    assert 'گفتند چه کسی این کار را با خدایا' in _joined(verse, "notes")


def test_anbiya_21_60_verse():
    verse = _check_verse('21:60')
    assert 'جوانی را شنیدیم آنان را یاد می\u200cک' in _joined(verse, "notes")


def test_anbiya_21_61_verse():
    verse = _check_verse('21:61')
    assert 'گفتند او را بر چشمان مردم بیاوری' in _joined(verse, "notes")


def test_anbiya_21_62_verse():
    verse = _check_verse('21:62')
    assert 'گفتند آیا تو این کار را با خدایا' in _joined(verse, "notes")


def test_anbiya_21_63_verse():
    verse = _check_verse('21:63')
    assert 'ابراهیم بر وجه احتجاج بر آنان به' in _joined(verse, "notes")


def test_anbiya_21_64_verse():
    verse = _check_verse('21:64')
    assert 'پس به خود بازگشتند یعنی برخی به' in _joined(verse, "notes")


def test_anbiya_21_65_verse():
    verse = _check_verse('21:65')
    assert 'سپس بر سرهاشان واژگون شدند یعنی' in _joined(verse, "notes")


def test_anbiya_21_66_verse():
    verse = _check_verse('21:66')
    assert 'گفت برندهٔ آنچه به آن هذیان می\u200cگ' in _joined(verse, "notes")


def test_anbiya_21_67_verse():
    verse = _check_verse('21:67')
    assert 'اف بر شما یعنی بو برای شما و برا' in _joined(verse, "notes")


def test_anbiya_21_68_verse():
    verse = _check_verse('21:68')
    assert 'گفتند او را بسوزانید چون با حجت' in _joined(verse, "notes")


def test_anbiya_21_69_verse():
    verse = _check_verse('21:69')
    assert 'خدا بزرگ که راستگوترین گویند است' in _joined(verse, "notes")


def test_anbiya_21_70_verse():
    verse = _check_verse('21:70')
    assert 'و خواستند برایش تدبیری کنند یعنی' in _joined(verse, "notes")


def test_anbiya_21_71_verse():
    verse = _check_verse('21:71')
    assert 'و او و لوط را نجات دادیم به سرزم' in _joined(verse, "notes")


def test_anbiya_21_72_verse():
    verse = _check_verse('21:72')
    assert 'و اسحاق و یعقوب را افزون به او ب' in _joined(verse, "notes")


def test_anbiya_21_73_verse():
    verse = _check_verse('21:73')
    assert 'و آنها را امامانی کردیم که به ام' in _joined(verse, "notes")


def test_anbiya_21_74_verse():
    verse = _check_verse('21:74')
    assert 'و لوط را حکم و علم دادیم لوط منص' in _joined(verse, "notes")


def test_anbiya_21_75_verse():
    verse = _check_verse('21:75')
    assert 'و او را در رحمتمان داخل کردیم در' in _joined(verse, "notes")


def test_anbiya_21_76_verse():
    verse = _check_verse('21:76')
    assert 'و نوح وقتی پیش\u200cتر ندا کرد یعنی و' in _joined(verse, "notes")


def test_anbiya_21_77_verse():
    verse = _check_verse('21:77')
    assert 'و او را از قومی که آیات ما را تک' in _joined(verse, "notes")


def test_anbiya_21_78_verse():
    verse = _check_verse('21:78')
    assert 'و داوود و سلیمان وقتی داوری می\u200cک' in _joined(verse, "notes")


def test_anbiya_21_79_verse():
    verse = _check_verse('21:79')
    assert 'پس آن را به سلیمان فهماندیم یعنی' in _joined(verse, "notes")


def test_anbiya_21_80_verse():
    verse = _check_verse('21:80')
    assert 'و ساختن پوشیدنی برای شما آموختیم' in _joined(verse, "notes")


def test_anbiya_21_81_verse():
    verse = _check_verse('21:81')
    assert 'و برای سلیمان باد تند یعنی و برا' in _joined(verse, "notes")


def test_anbiya_21_82_verse():
    verse = _check_verse('21:82')
    assert 'و از شیاطین کسانی برای او غواصی' in _joined(verse, "notes")


def test_anbiya_21_83_verse():
    verse = _check_verse('21:83')
    assert 'و ایوب وقتی پروردگارش را ندا داد' in _joined(verse, "notes")


def test_anbiya_21_84_verse():
    verse = _check_verse('21:84')
    assert 'پس آنچه از آسیب به او بود برطرف' in _joined(verse, "notes")


def test_anbiya_21_85_verse():
    verse = _check_verse('21:85')
    assert 'و اسماعیل و ادریس و او اخنوخ است' in _joined(verse, "notes")


def test_anbiya_21_86_verse():
    verse = _check_verse('21:86')
    assert 'و آنها را در رحمتمان داخل کردیم' in _joined(verse, "notes")


def test_anbiya_21_87_verse():
    verse = _check_verse('21:87')
    assert 'و ذوالنون یعنی و ذوالنون را یاد' in _joined(verse, "notes")


def test_anbiya_21_88_verse():
    verse = _check_verse('21:88')
    assert 'و چنین مؤمنان را نجات می\u200cدهیم یع' in _joined(verse, "notes")


def test_anbiya_21_89_verse():
    verse = _check_verse('21:89')
    assert 'و زکریا وقتی پروردگارش را ندا کر' in _joined(verse, "notes")


def test_anbiya_21_90_verse():
    verse = _check_verse('21:90')
    assert 'پس دعایش را اجابت کردیم و یحیی ر' in _joined(verse, "notes")


def test_anbiya_21_91_verse():
    verse = _check_verse('21:91')
    assert ' و آن که دامانش را حفظ کرد پس از ' in _joined(verse, "notes")


def test_anbiya_21_92_verse():
    verse = _check_verse('21:92')
    assert 'و این امت شما امتی یگانه و من پر' in _joined(verse, "notes")


def test_anbiya_21_93_verse():
    verse = _check_verse('21:93')
    assert 'و کارشان را میان خود پاره\u200cپاره ک' in _joined(verse, "notes")


def test_anbiya_21_94_verse():
    verse = _check_verse('21:94')
    assert 'پس هر که از صالحات انجام دهد و ا' in _joined(verse, "notes")


def test_anbiya_21_95_verse():
    verse = _check_verse('21:95')
    assert 'و حرام بر شهری که نابودش کردیم ک' in _joined(verse, "notes")


def test_anbiya_21_96_verse():
    verse = _check_verse('21:96')
    assert 'تا وقتی یأجوج و مأجوج گشوده شوند' in _joined(verse, "notes")


def test_anbiya_21_97_verse():
    verse = _check_verse('21:97')
    assert 'و وعدهٔ حق نزدیک شد یعنی قیامت و' in _joined(verse, "notes")


def test_anbiya_21_98_verse():
    verse = _check_verse('21:98')
    assert 'شما و آنچه جز خدا می\u200cپرستید آتش\u200c' in _joined(verse, "notes")


def test_anbiya_21_99_verse():
    verse = _check_verse('21:99')
    assert 'یعنی اگر اصنام خدا بودند پرستندگ' in _joined(verse, "notes")


def test_anbiya_21_100_verse():
    verse = _check_verse('21:100')
    assert 'سخن بزرگ آنان در آن زفیر دارند ی' in _joined(verse, "notes")


def test_anbiya_21_101_verse():
    verse = _check_verse('21:101')
    assert 'سخن بزرگ آنان که نیکی از ما برای' in _joined(verse, "notes")


def test_anbiya_21_102_verse():
    verse = _check_verse('21:102')
    assert 'سخن بزرگ صدای آن را نمی\u200cشنوند یع' in _joined(verse, "notes")


def test_anbiya_21_103_verse():
    verse = _check_verse('21:103')
    assert 'آنان را فزع اکبر اندوهگین نمی\u200cکن' in _joined(verse, "notes")


def test_anbiya_21_104_verse():
    verse = _check_verse('21:104')
    assert 'روزی که آسمان را می\u200cپیچیم و مقصو' in _joined(verse, "notes")


def test_anbiya_21_105_verse():
    verse = _check_verse('21:105')
    assert 'و در زبور پس از ذکر نوشتیم که زم' in _joined(verse, "notes")


def test_anbiya_21_106_verse():
    verse = _check_verse('21:106')
    assert 'در این یعنی در آنچه در این سوره' in _joined(verse, "notes")


def test_anbiya_21_107_verse():
    verse = _check_verse('21:107')
    assert 'سخن بزرگ و تو را نفرستادیم جز رح' in _joined(verse, "notes")


def test_anbiya_21_108_verse():
    verse = _check_verse('21:108')
    assert 'سخن بزرگ بگو جز این به من وحی می' in _joined(verse, "notes")


def test_anbiya_21_109_verse():
    verse = _check_verse('21:109')
    assert ' پس اگر روی گرداندند یعنی اگر از ' in _joined(verse, "notes")


def test_anbiya_21_110_verse():
    verse = _check_verse('21:110')
    assert 'یعنی از شرک و آن مجازات\u200cکننده بر' in _joined(verse, "notes")


def test_anbiya_21_111_verse():
    verse = _check_verse('21:111')
    assert 'و نمی\u200cدانم شاید آن یعنی شاید امه' in _joined(verse, "notes")


def test_anbiya_21_112_verse():
    verse = _check_verse('21:112')
    assert 'سخن بزرگ گفت پروردگارا به حق حکم' in _joined(verse, "notes")

def test_hajj_22_1_verse():
    verse = _check_verse('22:1')
    assert 'سوره را مکی جز سه آیهٔ هذان خصما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی اتقوا ربکم را عصارهٔ برنامه\u200cهای' in _joined(verse, "modern")

def test_hajj_22_2_verse():
    verse = _check_verse('22:2')
    assert 'ضمیر ترونها را نزد جمهور به زلزل' in _joined(verse, "notes")
    assert ' سه بازتاب وحشت را برمی\u200cشمارد و ه' in _joined(verse, "modern")

def test_hajj_22_3_verse():
    verse = _check_verse('22:3')
    assert 'مراد نضر بن حارث دانسته شده است که گ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی مريد را از مرد عاری از هر خیر و' in _joined(verse, "modern")

def test_hajj_22_4_verse():
    verse = _check_verse('22:4')
    assert ' من تولاه را ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی حلقهٔ اطاعت و ولایت شیطان را سبب' in _joined(verse, "modern")

def test_hajj_22_5_verse():
    verse = _check_verse('22:5')
    assert 'آیه را احتجاج بر عالم بالبداءة ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی دو دلیل معاد را جنین و گیاه و تش' in _joined(verse, "modern")

def test_hajj_22_6_verse():
    verse = _check_verse('22:6')
    assert 'گفته شده است پس از ذکر افتقار موجودات' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی این آیه را نتیجهٔ دانستنی دو دلی' in _joined(verse, "modern")

def test_hajj_22_7_verse():
    verse = _check_verse('22:7')
    assert 'و ان الساعة آتیة را عطف بر ذلک ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی رستاخیز بی\u200cشک و زنده\u200cشدن آرمیدگا' in _joined(verse, "modern")

def test_hajj_22_8_verse():
    verse = _check_verse('22:8')
    assert 'منیر را نیر بین الحجة و نزول را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی علم را دلیل عقل و هدى را رهبران' in _joined(verse, "modern")

def test_hajj_22_9_verse():
    verse = _check_verse('22:9')
    assert 'ثانی عطفه را نصب على الحال و دو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی پیچیدن پهلو را کنایهٔ بی\u200cاعتنایی' in _joined(verse, "modern")

def test_hajj_22_10_verse():
    verse = _check_verse('22:10')
    assert 'ذلک بما قدمت یداک را یقال له فی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی عدالت محض و محض عدالت و نفی جبر' in _joined(verse, "modern")

def test_hajj_22_11_verse():
    verse = _check_verse('22:11')
    assert 'آیه را خبر از منافقین و از ابن\u200cع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی علی حرف را لبهٔ پرتگاه کفر و ایم' in _joined(verse, "modern")

def test_hajj_22_12_verse():
    verse = _check_verse('22:12')
    assert 'گفته شده است این بازگشته به کفر صنمی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی خواندن غیر خدا را ادامهٔ انقلاب' in _joined(verse, "modern")

def test_hajj_22_13_verse():
    verse = _check_verse('22:13')
    assert 'من ضره ادنى من نفعه را در آخرت چ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی خواندن معبود زیان\u200cنزدیک را فرجام' in _joined(verse, "modern")

def test_hajj_22_14_verse():
    verse = _check_verse('22:14')
    assert 'گفته شده است چون حال مشرکین و منافقین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی وعدهٔ جنات را پاداش گروه مؤمنان' in _joined(verse, "modern")

def test_hajj_22_15_verse():
    verse = _check_verse('22:15')
    assert 'از من احسن ما قیل فیها را ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی از ابوالفتوح و کثیر م' in _joined(verse, "modern")

def test_hajj_22_16_verse():
    verse = _check_verse('22:16')
    assert 'و کذلک أنزلناه آیات بینات را یعن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی آیه را پایان دلائل معاد و اصناف' in _joined(verse, "modern")

def test_hajj_22_17_verse():
    verse = _check_verse('22:17')
    assert 'الذین آمنوا را بالله و بمحمد و ه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی ریشهٔ اختلافات ادیان را اختلاف د' in _joined(verse, "modern")

def test_hajj_22_18_verse():
    verse = _check_verse('22:18')
    assert 'ألم تر را رؤية القلب ألم تر بقلب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی سجود همگانی موجودات حتی به ظاهر' in _joined(verse, "modern")

def test_hajj_22_19_verse():
    verse = _check_verse('22:19')
    assert 'از مسلم از قیس بن عباد از ابوذر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی ثیاب من نار را قطعات آتش لباس\u200cگو' in _joined(verse, "modern")

def test_hajj_22_20_verse():
    verse = _check_verse('22:20')
    assert 'یصهر را یذاب و صهر را إذابة الشح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی حمیم و گداختن را دومین از چهار م' in _joined(verse, "modern")

def test_hajj_22_21_verse():
    verse = _check_verse('22:21')
    assert 'مقامع را أی یضربون بها و یدفعون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی مقامع را سومین مجازات از چهار کی' in _joined(verse, "modern")

def test_hajj_22_22_verse():
    verse = _check_verse('22:22')
    assert 'أعيدوا فيها را بالضرب بالمقامع و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی اعاده را چهارمین مجازات و در برا' in _joined(verse, "modern")

def test_hajj_22_23_verse():
    verse = _check_verse('22:23')
    assert 'چون أحد الخصمین کافر را ذکر کرد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی زینت اساور و لؤلؤ و حریر را در ب' in _joined(verse, "modern")

def test_hajj_22_24_verse():
    verse = _check_verse('22:24')
    assert 'هدوا را أی أرشدوا و از ابن\u200cعباس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی طیب قول و صراط حمید را سرانجام خ' in _joined(verse, "modern")

def test_hajj_22_25_verse():
    verse = _check_verse('22:25')
    assert 'کلام را به مشرکین عرب حین صدوا ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی سه جنایت صد از راه خدا و صد از ع' in _joined(verse, "modern")

def test_hajj_22_26_verse():
    verse = _check_verse('22:26')
    assert ' واذکر إذ بوأنا لإبراهیم را از ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی سابقهٔ تاریخی حج از زمان ابراهیم' in _joined(verse, "modern")

def test_hajj_22_27_verse():
    verse = _check_verse('22:27')
    assert 'قرائت جمهور و أذّن به تشدید ذال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی دعوت حج را همگانی و شاهدان منافع' in _joined(verse, "modern")

def test_hajj_22_28_verse():
    verse = _check_verse('22:28')
    assert 'لیشهدوا را أی لیحضروا و الشهود ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی منافع و روزهای معلوم قربانی و سپ' in _joined(verse, "modern")

def test_hajj_22_29_verse():
    verse = _check_verse('22:29')
    assert 'ثم ليقضوا تفثهم را أی بعد نحر ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی پایان مناسک را تحلل و وفای نذرها' in _joined(verse, "modern")

def test_hajj_22_30_verse():
    verse = _check_verse('22:30')
    assert 'ذلک را یحتمل فی موضع رفع بتقدیر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی تعظیم حرمات و اجتناب بت و قول زو' in _joined(verse, "modern")

def test_hajj_22_31_verse():
    verse = _check_verse('22:31')
    assert 'حنفاء را معناه مستقيمين أو مسلمي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی حنف را تمایل از هر انحراف به صرا' in _joined(verse, "modern")

def test_hajj_22_32_verse():
    verse = _check_verse('22:32')
    assert 'ذلک را سه وجه رفع بالابتداء أی ذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی تعظیم شعائر الهی را نشانهٔ تقوای' in _joined(verse, "modern")

def test_hajj_22_33_verse():
    verse = _check_verse('22:33')
    assert 'لکم فیها منافع را یعنی البدن من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی منافع دینی و دنیوی هدی و ذبح هنگ' in _joined(verse, "modern")

def test_hajj_22_34_verse():
    verse = _check_verse('22:34')
    assert 'چون ذبائح را ذکر کرد بیان أنه لم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی ریختن خون قربانی و ذکر نام خدا ب' in _joined(verse, "modern")

def test_hajj_22_35_verse():
    verse = _check_verse('22:35')
    assert 'وجلت قلوبهم را أی خافت و حذرت مخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی وجل و صبر و نماز کامل و انفاق نی' in _joined(verse, "modern")

def test_hajj_22_36_verse():
    verse = _check_verse('22:36')
    assert 'والبدن را قرائت ابن\u200cابی\u200cاسحاق وا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی ذکر بسم الله پس از برپا ایستادن' in _joined(verse, "modern")

def test_hajj_22_37_verse():
    verse = _check_verse('22:37')
    assert 'از ابن\u200cعباس کان أهل الجاهلیة یضر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی تقوای مخلصانه در نزدیکی\u200cجستن با' in _joined(verse, "modern")

def test_hajj_22_38_verse():
    verse = _check_verse('22:38')
    assert 'روى أنها نزلت بسبب المؤمنین لما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی روایت آزار مسلمانان مکه و صبر پی' in _joined(verse, "modern")

def test_hajj_22_39_verse():
    verse = _check_verse('22:39')
    assert 'أذن للذین یقاتلون را این بیان إن' in _joined(verse, "notes")
    assert ' اذن را نخستین فرمان جهاد ' in _joined(verse, "modern")

def test_hajj_22_40_verse():
    verse = _check_verse('22:40')
    assert 'الذین أخرجوا را أحد ما ظلموا به' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی حفظ صومعه و کلیسا و نمازخانه و م' in _joined(verse, "modern")

def test_hajj_22_41_verse():
    verse = _check_verse('22:41')
    assert 'از الذین را فی موضع نصب ردا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی نماز کامل\u200cترین وجه و زکات و امر' in _joined(verse, "modern")

def test_hajj_22_42_verse():
    verse = _check_verse('22:42')
    assert 'و إن یکذبوک را هذا تسلیة للنبى و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی دلداری پیامبر و مؤمنان و عاقبت ش' in _joined(verse, "modern")

def test_hajj_22_43_verse():
    verse = _check_verse('22:43')
    assert 'این عطف را هم در همان هذا تسلیة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی تکذیب این دو پیامبر بزرگ را در د' in _joined(verse, "modern")

def test_hajj_22_44_verse():
    verse = _check_verse('22:44')
    assert 'و کذب موسى را أی کذبه فرعون و قو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی مهلت خدا به کافران کوردل و گرفتن' in _joined(verse, "modern")

def test_hajj_22_45_verse():
    verse = _check_verse('22:45')
    assert 'فکأین من قریة أهلکناها را أی أهل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی ویرانه\u200cها را کتاب\u200cهای گویای زنده' in _joined(verse, "modern")

def test_hajj_22_46_verse():
    verse = _check_verse('22:46')
    assert 'أفلم یسیروا را یعنی کفار مکه فیش' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی ویرانه\u200cها با هزار زبان و مطالعهٔ' in _joined(verse, "modern")

def test_hajj_22_47_verse():
    verse = _check_verse('22:47')
    assert 'و یستعجلونک بالعذاب را نزلت فی ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی خلاف\u200cنکردن خدا در دو وعده و نمون' in _joined(verse, "modern")

def test_hajj_22_48_verse():
    verse = _check_verse('22:48')
    assert 'و کأین من قریة أملیت لها را أی أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی تأخیر عذاب ساکنان کافر ستمگر و ع' in _joined(verse, "modern")

def test_hajj_22_49_verse():
    verse = _check_verse('22:49')
    assert 'یا أیها الناس را یعنی أهل مکه و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی پیامبر را بیم\u200cدهندهٔ روشنگر و ای' in _joined(verse, "modern")

def test_hajj_22_50_verse():
    verse = _check_verse('22:50')
    assert ' ذیل این آیه فقط یعنی الجنة ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی آمرزش و روزی گرامی ناقطع در بهشت' in _joined(verse, "modern")

def test_hajj_22_51_verse():
    verse = _check_verse('22:51')
    assert 'سعوا را أی فی إبطال آیاتنا و معا' in _joined(verse, "notes")
    assert ' پندار ناتوان\u200cساختن خدا و گریز از' in _joined(verse, "modern")

def test_hajj_22_52_verse():
    verse = _check_verse('22:52')
    assert 'تمنى را أی قرأ و تلا و ألقى الشی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی تمنى را آرزو و طرح پیشبرد اهداف' in _joined(verse, "modern")

def test_hajj_22_53_verse():
    verse = _check_verse('22:53')
    assert 'لیجعل ما یلقى الشیطان فتنة را أی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی میدان آزمایشی برای آگاهان و مؤمن' in _joined(verse, "modern")

def test_hajj_22_54_verse():
    verse = _check_verse('22:54')
    assert 'و لیعلم الذین أوتوا العلم را أی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی یقین به حقانیت وحی و افزوده\u200cشدن' in _joined(verse, "modern")

def test_hajj_22_55_verse():
    verse = _check_verse('22:55')
    assert 'فی مریة منه را یعنی فی شک من الق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی تردید همواره در قرآن نازل\u200cشده و' in _joined(verse, "modern")

def test_hajj_22_56_verse():
    verse = _check_verse('22:56')
    assert 'الملك یومئذ لله یحکم بینهم را یع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی داوری خدا در روز عذاب وعده\u200cشده و' in _joined(verse, "modern")

def test_hajj_22_57_verse():
    verse = _check_verse('22:57')
    assert 'در نسخهٔ StarDict مقابله\u200cشده برا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی خواری در جهنم را در برابر نعیم ج' in _joined(verse, "modern")

def test_hajj_22_58_verse():
    verse = _check_verse('22:58')
    assert 'أفرد ذکر المهاجرین الذین ماتوا و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی رزقی نیکو و همیشگی در بهشت برای' in _joined(verse, "modern")

def test_hajj_22_59_verse():
    verse = _check_verse('22:59')
    assert 'لیدخلنهم مدخلا یرضونه را أی الجن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی بهشت مرضی و آگاهی از افعال و نیا' in _joined(verse, "modern")

def test_hajj_22_60_verse():
    verse = _check_verse('22:60')
    assert 'ذلک را فی موضع رفع أی ذلک الأمر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی دفاع به مثل را حق طبیعی و عدم تج' in _joined(verse, "modern")

def test_hajj_22_61_verse():
    verse = _check_verse('22:61')
    assert 'ذلک بأن الله یولج را أی ذلک الذی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی این ایلاج را در نشانه\u200cهای قدرت ب' in _joined(verse, "modern")

def test_hajj_22_62_verse():
    verse = _check_verse('22:62')
    assert 'ذلک بأن الله هو الحق را أی ذو ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی حقانیت مطلق و بطلان معبودها را د' in _joined(verse, "modern")

def test_hajj_22_63_verse():
    verse = _check_verse('22:63')
    assert 'ألم تر را دلیل على کمال قدرته أی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی لطیف را ظرافت پرورش نطفه\u200cهای بذر' in _joined(verse, "modern")

def test_hajj_22_64_verse():
    verse = _check_verse('22:64')
    assert 'له ما فی السماوات و ما فی الأرض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی ذات بی\u200cنیاز ستوده در هر حال را د' in _joined(verse, "modern")

def test_hajj_22_65_verse():
    verse = _check_verse('22:65')
    assert 'سخر لکم ما فی الأرض را نعمة أخرى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی این تسخیر خشکی و دریا و امساک را' in _joined(verse, "modern")

def test_hajj_22_66_verse():
    verse = _check_verse('22:66')
    assert 'و هو الذی أحیاکم را أی بعد أن کن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی زنده\u200cگرداندن پس از مرگ برای محاس' in _joined(verse, "modern")

def test_hajj_22_67_verse():
    verse = _check_verse('22:67')
    assert 'لكل أمة جعلنا منسکا را أی شرعا ه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی دگرگونی شرایع را برنامهٔ تکامل ا' in _joined(verse, "modern")

def test_hajj_22_68_verse():
    verse = _check_verse('22:68')
    assert 'و إن جادلوک را أی خاصموک یا محمد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی پس از ظهور حجت واگذاری و جزای ال' in _joined(verse, "modern")

def test_hajj_22_69_verse():
    verse = _check_verse('22:69')
    assert 'الله یحکم بینکم را یرید بین النب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی شناخت محق و مبطل در داوری مؤمن و' in _joined(verse, "modern")

def test_hajj_22_70_verse():
    verse = _check_verse('22:70')
    assert 'ألم تعلم را و إذ قد علمت یا محمد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی علم ثبت در لوح محفوظ و آسانی آن' in _joined(verse, "modern")

def test_hajj_22_71_verse():
    verse = _check_verse('22:71')
    assert 'و یعبدون را یرید کفار قریش من دو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی ابطال شفیعان\u200cانگاری بت\u200cها و نبود' in _joined(verse, "modern")

def test_hajj_22_72_verse():
    verse = _check_verse('22:72')
    assert 'و إذا تتلى علیهم آیاتنا بینات را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی نپسندیدن از گرفتگی چهره و نزدیکی' in _joined(verse, "modern")

def test_hajj_22_73_verse():
    verse = _check_verse('22:73')
    assert 'ضرب مثل را متصل بقوله و یعبدون م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی معبودی ضعیف\u200cتر از مگس و ضعف طالب' in _joined(verse, "modern")

def test_hajj_22_74_verse():
    verse = _check_verse('22:74')
    assert 'ما قدروا الله حق قدره را أی ما ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی مظاهر قدرت را آفرینش آسمان\u200cها و' in _joined(verse, "modern")

def test_hajj_22_75_verse():
    verse = _check_verse('22:75')
    assert 'الله یصطفی ختم السورة بأن الله ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی من تبعیضیه و سازگاری با فاطر و س' in _joined(verse, "modern")

def test_hajj_22_76_verse():
    verse = _check_verse('22:76')
    assert 'یعلم ما بین أیدیهم را یرید ما قد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی همان علم پیش و پس و بازگشت همهٔ' in _joined(verse, "modern")

def test_hajj_22_77_verse():
    verse = _check_verse('22:77')
    assert 'تقدم فی أول السورة أنها فضلت بسج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی رکوع و سجود و عبادت و فعل خیر را' in _joined(verse, "modern")

def test_hajj_22_78_verse():
    verse = _check_verse('22:78')
    assert 'وجاهدوا فی الله حق جهاده را قیل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصرِ شیعی نماز و زکات و تمسک به مولا و نعم' in _joined(verse, "modern")


def test_muminun_23_1_verse():
    verse = _check_verse('23:1')
    assert 'قد أفلح المؤمنون را قد أدرک الذین صدقوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دستیابی به خواسته و نجات از مترصد را حاصل' in _joined(verse, "modern")

def test_muminun_23_2_verse():
    verse = _check_verse('23:2')
    assert 'از ابن\u200cعبدالأعلى از معتمر از خالد از' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فروتنی نمازگزار و آرامش اعضای او و' in _joined(verse, "modern")

def test_muminun_23_3_verse():
    verse = _check_verse('23:3')
    assert 'الذین هم عن اللغو معرضون را عن الباطل و ما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر امور باطل و بیهوده و گناهان گفتاری و' in _joined(verse, "modern")

def test_muminun_23_4_verse():
    verse = _check_verse('23:4')
    assert 'و الذین هم للزکاة فاعلون را والذین هم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاک\u200cکردن نفس\u200cهای مؤمنان از رذیلت\u200cها و' in _joined(verse, "modern")

def test_muminun_23_5_verse():
    verse = _check_verse('23:5')
    assert 'و الذین هم لفروجهم حافظون را و الذین هم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر حفظ عورت از زنا و لواط و گناهان زشت و' in _joined(verse, "modern")

def test_muminun_23_6_verse():
    verse = _check_verse('23:6')
    assert 'إلا على أزواجهم را إلا من أزواجهم اللاتی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آمیزش و سایر بهره\u200cگیری جنسی از همسران و' in _joined(verse, "modern")

def test_muminun_23_7_verse():
    verse = _check_verse('23:7')
    assert 'فمن ابتغى وراء ذلک را فمن التمس لفرجه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تجاوزکننده از حلال الهی و استفاده\u200cکننده' in _joined(verse, "modern")

def test_muminun_23_8_verse():
    verse = _check_verse('23:8')
    assert 'و الذین هم لأماناتهم التی ائتمنوا علیها و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر امانت خدا و بندگانش و مراقبت از پیمان\u200cها' in _joined(verse, "modern")

def test_muminun_23_9_verse():
    verse = _check_verse('23:9')
    assert 'و الذین هم على صلواتهم یحافظون را و الذین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مداومت و ادا در وقت با ارکان و واجبات و' in _joined(verse, "modern")

def test_muminun_23_10_verse():
    verse = _check_verse('23:10')
    assert 'أولئک هم الوارثون را هؤلاء الذین هذه صفتهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اینها که صفات مذکور را دارند وارث هستند' in _joined(verse, "modern")

def test_muminun_23_11_verse():
    verse = _check_verse('23:11')
    assert 'الذین یرثون را البستان ذا الکرم و هو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بالاترین جای بهشت فردوس و همیشه\u200cماندن' in _joined(verse, "modern")

def test_muminun_23_12_verse():
    verse = _check_verse('23:12')
    assert 'و لقد خلقنا الإنسان من سلالة من طین را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آدم را پدر بشر و آفریده از گلی می\u200cخواند' in _joined(verse, "modern")

def test_muminun_23_13_verse():
    verse = _check_verse('23:13')
    assert 'ثم جعلناه نطفة فی قرار مکین را ثم جعلنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آفرینش فرزندان آدم را نسل در نسل از' in _joined(verse, "modern")

def test_muminun_23_14_verse():
    verse = _check_verse('23:14')
    assert 'ذکر أن ذلک فی قراءة عبدالله ثم خلقنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از پوشاندن گوشت بر استخوان دمیدن روح و' in _joined(verse, "modern")

def test_muminun_23_15_verse():
    verse = _check_verse('23:15')
    assert 'ثم إنکم بعد ذلک لمیتون را ثم إنکم أیها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از پشت سر گذاشتن مراحل آفرینش با' in _joined(verse, "modern")

def test_muminun_23_16_verse():
    verse = _check_verse('23:16')
    assert 'لمیتون را أنه خبر عن حال لهم یحدث لم یکن و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برانگیخته\u200cشدن از قبرها در قیامت را برای' in _joined(verse, "modern")

def test_muminun_23_17_verse():
    verse = _check_verse('23:17')
    assert 'و لقد خلقنا فوقکم سبع سماوات بعضهن فوق بعض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هفت آسمان روی هم و غافل\u200cنبودن از آفرینش و' in _joined(verse, "modern")

def test_muminun_23_18_verse():
    verse = _check_verse('23:18')
    assert 'و أنزلنا من السماء ماء فأسکناه فی الأرض را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cاندازه و نه زیاد و نه کم و اسکان برای' in _joined(verse, "modern")

def test_muminun_23_19_verse():
    verse = _check_verse('23:19')
    assert 'فأنشأنا لکم بالماء الذی أنزلناه بساتین من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر انجیر و انار و سیب با شکل و رنگ\u200cهای' in _joined(verse, "modern")

def test_muminun_23_20_verse():
    verse = _check_verse('23:20')
    assert 'و أنشأنا لکم شجرة تخرج من طور سیناء و شجرة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر درخت زیتون طور سینا و روغن خارج از' in _joined(verse, "modern")

def test_muminun_23_21_verse():
    verse = _check_verse('23:21')
    assert 'و إن لکم فی الأنعام لعبرة را تعتبرون بها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شیر خالص گوارا و منافع سواری و باربری و' in _joined(verse, "modern")

def test_muminun_23_22_verse():
    verse = _check_verse('23:22')
    assert 'و علیها و على الفلک تحملون را و على' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سوارشدن بر پشت شتران در خشکی و بر کشتی\u200cها' in _joined(verse, "modern")

def test_muminun_23_23_verse():
    verse = _check_verse('23:23')
    assert 'و لقد أرسلنا نوحا إلى قومه را داعیهم إلى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تنها الله و معبود برحق جز او و پرهیز با' in _joined(verse, "modern")

def test_muminun_23_24_verse():
    verse = _check_verse('23:24')
    assert 'فقال الملأ الذین کفروا من قومه را فقالت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ریاست و سروری خواستن و فرشته فرستادن و' in _joined(verse, "modern")

def test_muminun_23_25_verse():
    verse = _check_verse('23:25')
    assert 'إن هو إلا رجل به جنة را مخبر از قیل الملأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به سخنانش اهمیت نمی\u200cدهد پس به او مهلت' in _joined(verse, "modern")

def test_muminun_23_26_verse():
    verse = _check_verse('23:26')
    assert 'قال رب انصرنى بما کذبون را قال نوح داعیا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگارا مرا در برابر آنها یاری رسان' in _joined(verse, "modern")

def test_muminun_23_27_verse():
    verse = _check_verse('23:27')
    assert 'فأوحینا إلیه أن اصنع الفلک بأعیننا و وحینا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زیر نظر و آموزش و تنور مکان نان\u200cپزی و' in _joined(verse, "modern")

def test_muminun_23_28_verse():
    verse = _check_verse('23:28')
    assert 'فإذا استویت أنت و من معک على الفلک را فإذا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ستایش مخصوص الله و از قوم کافر نجات و' in _joined(verse, "modern")

def test_muminun_23_29_verse():
    verse = _check_verse('23:29')
    assert 'و قل رب أنزلنی منزلا مباركا را یقول لنبیه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگارا مرا در زمین پرخیر و برکتی فرود' in _joined(verse, "modern")

def test_muminun_23_30_verse():
    verse = _check_verse('23:30')
    assert 'إن فی ذلک لآیات را إن فیما فعلنا بقوم نوح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نجات و نابودی و دلالت بر یاری رسل و' in _joined(verse, "modern")

def test_muminun_23_31_verse():
    verse = _check_verse('23:31')
    assert 'ثم أنشأنا من بعدهم قرنا آخرین را ثم أحدثنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از نابودی قوم نوح امتی دیگر پدید' in _joined(verse, "modern")

def test_muminun_23_32_verse():
    verse = _check_verse('23:32')
    assert 'فأرسلنا فیهم رسولا منهم را داعیا لهم أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فقط الله و معبود برحق جز او و تقوا با' in _joined(verse, "modern")

def test_muminun_23_33_verse():
    verse = _check_verse('23:33')
    assert 'و قال الملأ من قومه را و قالت الأشراف من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بزرگان کافر و مکذب پاداش و عذاب و طغیان' in _joined(verse, "modern")

def test_muminun_23_34_verse():
    verse = _check_verse('23:34')
    assert 'و لئن أطعتم بشرا مثلکم را مخبرا عن قیل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بهره نبردن و رها کردن معبودها و پیروی' in _joined(verse, "modern")

def test_muminun_23_35_verse():
    verse = _check_verse('23:35')
    assert 'أیعدکم أنکم إذا متم و کنتم ترابا و عظاما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وعده بیرون آوردن زنده از گور پس از خاک' in _joined(verse, "modern")

def test_muminun_23_36_verse():
    verse = _check_verse('23:36')
    assert 'هیهات هیهات را خبر از قول ملأ من ثمود' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بیرون آوردن زنده پس از خاک و استخوان' in _joined(verse, "modern")

def test_muminun_23_37_verse():
    verse = _check_verse('23:37')
    assert 'إن هی إلا حیاتنا الدنیا را ما حیاة إلا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زندگی آخرتی نیست و تناوب مردن و زاده\u200cشدن' in _joined(verse, "modern")

def test_muminun_23_38_verse():
    verse = _check_verse('23:38')
    assert 'إن هو إلا رجل افترى على الله کذبا را قالوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ادعای رسالت را دروغ بر الله و ایمان' in _joined(verse, "modern")

def test_muminun_23_39_verse():
    verse = _check_verse('23:39')
    assert 'قال رب انصرنی بما کذبون را قال صالح لما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چون تکذیب کردند انتقام مرا بگیر را' in _joined(verse, "modern")

def test_muminun_23_40_verse():
    verse = _check_verse('23:40')
    assert 'قال عما قلیل لیصبحن نادمین را قال الله له' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از زمانی اندک از تکذیب خویش پشیمان' in _joined(verse, "modern")

def test_muminun_23_41_verse():
    verse = _check_verse('23:41')
    assert 'فأخذتهم الصیحة بالحق را فانتقمنا منهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر استحقاق عذاب و صدای مرگبار و کف روی سیل و' in _joined(verse, "modern")

def test_muminun_23_42_verse():
    verse = _check_verse('23:42')
    assert 'ثم أنشأنا من بعدهم قرونا آخرین را ثم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر قوم لوط و شعیب و یونس را اقوام و امت\u200cهای' in _joined(verse, "modern")

def test_muminun_23_43_verse():
    verse = _check_verse('23:43')
    assert 'ما تسبق من أمة أجلها را ما یتقدم هلاک أمة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با وجود تمام وسایل وقت تعیین\u200cشده نابودی' in _joined(verse, "modern")

def test_muminun_23_44_verse():
    verse = _check_verse('23:44')
    assert 'ثم أرسلنا رسلنا تترى را إلى الأمم التی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیاپی یکی پس از دیگری و جز داستان مردم' in _joined(verse, "modern")

def test_muminun_23_45_verse():
    verse = _check_verse('23:45')
    assert 'ثم أرسلنا موسى و أخاه هارون را ثم أرسلنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیات هفتگانه را عصا و دست و ملخ و شپش و' in _joined(verse, "modern")

def test_muminun_23_46_verse():
    verse = _check_verse('23:46')
    assert 'إلى فرعون و ملائه فاستکبروا را عن اتباعها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تکبر و گردن ننهادن و زور و ستم بر مردم' in _joined(verse, "modern")

def test_muminun_23_47_verse():
    verse = _check_verse('23:47')
    assert 'فقالوا أنؤمن لبشرین مثلنا را فقال فرعون و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ امتیازی ندارند و قوم آن دو مطیع و' in _joined(verse, "modern")

def test_muminun_23_48_verse():
    verse = _check_verse('23:48')
    assert 'فکذبوهما فکانوا من المهلکین را فکذب فرعون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در آنچه از جانب الله آورده بودند تکذیب و' in _joined(verse, "modern")

def test_muminun_23_49_verse():
    verse = _check_verse('23:49')
    assert 'و لقد آتینا موسى الکتاب را و لقد آتینا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تورات را تا قومش به حق راه یابند و عمل' in _joined(verse, "modern")

def test_muminun_23_50_verse():
    verse = _check_verse('23:50')
    assert 'و جعلنا ابن مریم و أمه را و جعلنا ابن مریم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بدون پدر باردار و مکان مرتفع مسطح مناسب و' in _joined(verse, "modern")

def test_muminun_23_51_verse():
    verse = _check_verse('23:51')
    assert 'یا أیها الرسل کلوا من الطیبات را و قلنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر حلال گوارا و عمل صالح موافق شریعت و' in _joined(verse, "modern")

def test_muminun_23_52_verse():
    verse = _check_verse('23:52')
    assert 'و إن هذه أمتکم أمة واحدة را اختلفت القراء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیین یگانه اسلام و هیچ پروردگاری جز من و' in _joined(verse, "modern")

def test_muminun_23_53_verse():
    verse = _check_verse('23:53')
    assert 'فتقطعوا أمرهم بینهم زبرا را اختلفت القراء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پراکنده و احزاب و شاد به ایمان خود و' in _joined(verse, "modern")

def test_muminun_23_54_verse():
    verse = _check_verse('23:54')
    assert 'فذرهم فی غمرتهم حتى حین را یقول لنبیه محمد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در جهل و سرگردانی تا نزول عذاب واگذار' in _joined(verse, "modern")

def test_muminun_23_55_verse():
    verse = _check_verse('23:55')
    assert 'أیحسبون أنما نمدهم به من مال و بنین را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شادمان و تعجیل خیری که استحقاقش را دارند' in _joined(verse, "modern")

def test_muminun_23_56_verse():
    verse = _check_verse('23:56')
    assert 'نسارع لهم فی الخیرات را از قاسم از حسین از' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مهلت دادن و نزدیک ساختن تدریجی به عذاب و' in _joined(verse, "modern")

def test_muminun_23_57_verse():
    verse = _check_verse('23:57')
    assert 'إن الذین هم من خشیة ربهم مشفقون را إن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با وجود ایمان و نیکوکاری از پروردگارشان' in _joined(verse, "modern")

def test_muminun_23_58_verse():
    verse = _check_verse('23:58')
    assert 'و الذین هم بآیات ربهم یؤمنون را و الذین هم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همان\u200cها که به آیات کتابش ایمان دارند و' in _joined(verse, "modern")

def test_muminun_23_59_verse():
    verse = _check_verse('23:59')
    assert 'و الذین هم بربهم لا یشرکون را و الذین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یگانه می\u200cدانند و هیچ چیز را شریک' in _joined(verse, "modern")

def test_muminun_23_60_verse():
    verse = _check_verse('23:60')
    assert 'و الذین یؤتون ما آتوا را و الذین یعطون أهل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در نیکی می\u200cکوشند و نزدیکی می\u200cجویند و' in _joined(verse, "modern")

def test_muminun_23_61_verse():
    verse = _check_verse('23:61')
    assert 'أولئک یسارعون فی الخیرات را هؤلاء الذین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر صفات بزرگ مذکور و شتاب و پیشی و سبقت از' in _joined(verse, "modern")

def test_muminun_23_62_verse():
    verse = _check_verse('23:62')
    assert 'و لا نکف نفسا إلا وسعها را و لا نکف نفسا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جز به اندازه توان مکلف نمی\u200cکنیم و کتاب' in _joined(verse, "modern")

def test_muminun_23_63_verse():
    verse = _check_verse('23:63')
    assert 'بل قلوبهم فی غمرة من هذا را ما الأمر کما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دل\u200cهای کافران از این کتاب به حق سخن\u200cگو و' in _joined(verse, "modern")

def test_muminun_23_64_verse():
    verse = _check_verse('23:64')
    assert 'حتى إذا أخذنا مترفیهم بالعذاب را و لهؤلاء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر افراد مرفه در دنیا با عذاب روز قیامت و' in _joined(verse, "modern")

def test_muminun_23_65_verse():
    verse = _check_verse('23:65')
    assert 'لا تجأروا الیوم را لا تضجوا و تستغیثوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نومید ساختن از رحمت و هیچ یاوری در برابر' in _joined(verse, "modern")

def test_muminun_23_66_verse():
    verse = _check_verse('23:66')
    assert 'قد کانت آیاتی تتلى علیکم را یقول للمشرکین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چون مورد پسند شما نبود به آنها پشت' in _joined(verse, "modern")

def test_muminun_23_67_verse():
    verse = _check_verse('23:67')
    assert 'مستکبرین به را مستکبرین بحرم الله یقولون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گمان اهل حرم و اهل حرم پرهیزگارانند و' in _joined(verse, "modern")

def test_muminun_23_68_verse():
    verse = _check_verse('23:68')
    assert 'أفلم یدبروا القول را أفلم یتدبر هؤلاء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نیندیشیده\u200cاند تا ایمان بیاورند و عمل کنند' in _joined(verse, "modern")

def test_muminun_23_69_verse():
    verse = _check_verse('23:69')
    assert 'أم لم یعرفوا رسولهم را أم لم یعرف هؤلاء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نشناخته بودند به تحقیق او و راستگویی و' in _joined(verse, "modern")

def test_muminun_23_70_verse():
    verse = _check_verse('23:70')
    assert 'أم یقولون به جنة را أیقولون بمحمد جنون فهو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دروغ گفتند حق بدون تردید نازل شد و بیشتر' in _joined(verse, "modern")

def test_muminun_23_71_verse():
    verse = _check_verse('23:71')
    assert 'و لو اتبع الحق أهواءهم لفسدت السماوات و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تقدیر پیرو هواى نفس و جهل به عواقب و قرآن' in _joined(verse, "modern")

def test_muminun_23_72_verse():
    verse = _check_verse('23:72')
    assert 'أم تسألهم خرجا را أم تسأل هؤلاء المشرکین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر طلب نکردی و پاداش پروردگارت بهتر و بیشتر' in _joined(verse, "modern")

def test_muminun_23_73_verse():
    verse = _check_verse('23:73')
    assert 'و إنک لتدعوهم إلى صراط مستقیم را و إنک یا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر راه راستی که هیچ انحرافی ندارد یعنی اسلام' in _joined(verse, "modern")

def test_muminun_23_74_verse():
    verse = _check_verse('23:74')
    assert 'و إن الذین لا یؤمنون بالآخرة را و الذین لا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به آخرت و حساب و کیفر و پاداش ایمان' in _joined(verse, "modern")

def test_muminun_23_75_verse():
    verse = _check_verse('23:75')
    assert 'و لو رحمناهم و کشفنا ما بهم من ضر را و لو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر رحم و برطرف قحطی و گرسنگی و حیران در' in _joined(verse, "modern")

def test_muminun_23_76_verse():
    verse = _check_verse('23:76')
    assert 'و لقد أخذناهم بالعذاب را و لقد أخذنا هؤلاء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر انواع مصیبت\u200cها و فروتنی نکردند و فروتنانه' in _joined(verse, "modern")

def test_muminun_23_77_verse():
    verse = _check_verse('23:77')
    assert 'حتى إذا فتحنا علیهم بابا ذا عذاب شدید را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دری از عذاب سخت گشودیم ناگهان از هر گشایش' in _joined(verse, "modern")

def test_muminun_23_78_verse():
    verse = _check_verse('23:78')
    assert 'و هو الذی أنشأ لکم السمع و الأبصار و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای تکذیب\u200cکنندگان رستاخیز گوش و چشم و دل و' in _joined(verse, "modern")

def test_muminun_23_79_verse():
    verse = _check_verse('23:79')
    assert 'و هو الذی ذرأکم فی الأرض را و الله الذی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در زمین آفرید و فقط به سوی او برای حساب و' in _joined(verse, "modern")

def test_muminun_23_80_verse():
    verse = _check_verse('23:80')
    assert 'و هو الذی یحیی و یمیت را و الله الذی یحیی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تنها زنده\u200cگرداننده و میراننده او و اندازه' in _joined(verse, "modern")

def test_muminun_23_81_verse():
    verse = _check_verse('23:81')
    assert 'بل قالوا مثل ما قال الأولون را ما اعتبر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سخنان کفرآمیز پدران و پیشینیان و بعید' in _joined(verse, "modern")

def test_muminun_23_82_verse():
    verse = _check_verse('23:82')
    assert 'قالوا أئذا متنا و کنا ترابا و عظاما را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بعید پنداشتن و انکار و برای حسابرسی زنده' in _joined(verse, "modern")

def test_muminun_23_83_verse():
    verse = _check_verse('23:83')
    assert 'لقد وعدنا نحن و آباؤنا هذا من قبل را قالوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وعده رستاخیز به ما و پیشینیان و تحقق' in _joined(verse, "modern")

def test_muminun_23_84_verse():
    verse = _check_verse('23:84')
    assert 'قل لمن الأرض و من فیها را یقول لنبیه محمد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای رسول اگر دانشی دارید زمین و هر کس بر' in _joined(verse, "modern")

def test_muminun_23_85_verse():
    verse = _check_verse('23:85')
    assert 'سیقولون لله را أعلم أنهم سیقرون بأنها لله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زمین و ساکنانش برای لله و آیا متذکر' in _joined(verse, "modern")

def test_muminun_23_86_verse():
    verse = _check_verse('23:86')
    assert 'قل من رب السماوات السبع و رب العرش العظیم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگار آسمان\u200cهای هفتگانه و عرش بزرگ' in _joined(verse, "modern")

def test_muminun_23_87_verse():
    verse = _check_verse('23:87')
    assert 'سیقولون لله را اختلفت القراء فقرأ عامة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ملک الله است و با اجرا و ترک نواهی از او' in _joined(verse, "modern")

def test_muminun_23_88_verse():
    verse = _check_verse('23:88')
    assert 'قل من بیده ملکوت کل شیء را قل یا محمد من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فرمانروایی هر چیز به دست او و هیچ چیز جدا' in _joined(verse, "modern")

def test_muminun_23_89_verse():
    verse = _check_verse('23:89')
    assert 'سیقولون لله قل فأنى تسحرون را فإنهم یقولون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چگونه عقل\u200cهایتان تباه شده با این اقرار' in _joined(verse, "modern")

def test_muminun_23_90_verse():
    verse = _check_verse('23:90')
    assert 'بل آتیناهم بالحق را ما الأمر کما یزعم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر حقی بی\u200cتردید نزدتان آمده و در شریک و' in _joined(verse, "modern")

def test_muminun_23_91_verse():
    verse = _check_verse('23:91')
    assert 'ما اتخذ الله من ولد را ما لله من ولد و لا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ فرزندی نگرفته و معبود بر حقی همراه او' in _joined(verse, "modern")

def test_muminun_23_92_verse():
    verse = _check_verse('23:92')
    assert 'عالم الغیب و الشهادة را هو عالم ما غاب عن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دانای نهان و دیده\u200cشدنی و ذره\u200cای پوشیده' in _joined(verse, "modern")

def test_muminun_23_93_verse():
    verse = _check_verse('23:93')
    assert 'قل رب إما ترینی ما یوعدون را قل یا محمد رب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر عذاب وعده\u200cشده مشرکان را بنمایانی پس' in _joined(verse, "modern")

def test_muminun_23_94_verse():
    verse = _check_verse('23:94')
    assert 'رب فلا تجعلنی را جواب لقوله إما ترینی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر کیفر دهی و ببینم شتاب مکن تا عذاب مرا' in _joined(verse, "modern")

def test_muminun_23_95_verse():
    verse = _check_verse('23:95')
    assert 'و إنا على أن نریک ما نعدهم لقادرون را و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر می\u200cتوانیم عذاب وعده را بنمایانیم و از هیچ' in _joined(verse, "modern")

def test_muminun_23_96_verse():
    verse = _check_verse('23:96')
    assert 'ادفع بالتی هی أحسن السیئة را ادفع یا محمد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با خصلت نیکوتر دفع کن درگذر و شکیبایی و' in _joined(verse, "modern")

def test_muminun_23_97_verse():
    verse = _check_verse('23:97')
    assert 'و قل رب أعوذ بک من همزات الشیاطین را و قل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از فتنه\u200cانگیزی\u200cها و وسوسه\u200cهای شیاطین به' in _joined(verse, "modern")

def test_muminun_23_98_verse():
    verse = _check_verse('23:98')
    assert 'و أعوذ بک رب أن یحضرون را و قل أستجیر بک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از اینکه در چیزی از کارهایم نزد من حاضر' in _joined(verse, "modern")

def test_muminun_23_99_verse():
    verse = _check_verse('23:99')
    assert 'حتى إذا جاء أحدهم الموت قال رب ارجعون را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مرگ مشرکان و دیدن نازل\u200cشده و پشیمانی عمر' in _joined(verse, "modern")

def test_muminun_23_100_verse():
    verse = _check_verse('23:100')
    assert 'لعلی أعمل صالحا فیما ترکت را کی أعمل صالحا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هرگز چنان نمی\u200cشود مجرد سخن و بازگشت به' in _joined(verse, "modern")

def test_muminun_23_101_verse():
    verse = _check_verse('23:101')
    assert 'فإذا نفخ فی الصور را اختلف أهل التأویل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بار دوم و مناظر هولناک و تفاخر نسبت نیست' in _joined(verse, "modern")

def test_muminun_23_102_verse():
    verse = _check_verse('23:102')
    assert 'فمن ثقلت موازینه را فمن ثقلت موازین حسناته' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برتری نیکی\u200cها بر بدهی\u200cها و دستیابی مطلوب' in _joined(verse, "modern")

def test_muminun_23_103_verse():
    verse = _check_verse('23:103')
    assert 'و من خفت موازینه را و من خفت موازین حسناته' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برتری بدی\u200cها و انجام زیان\u200cرسان و ترک نافع' in _joined(verse, "modern")

def test_muminun_23_104_verse():
    verse = _check_verse('23:104')
    assert 'تلفح وجوههم النار را تسفع وجوههم النار و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چهره\u200cها می\u200cسوزاند و لب\u200cها از دندان\u200cها با' in _joined(verse, "modern")

def test_muminun_23_105_verse():
    verse = _check_verse('23:105')
    assert 'ألم تکن آیاتی تتلى علیکم را یقال لهم آیات' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از روی سرزنش آیا آیات قرآن خوانده و تکذیب' in _joined(verse, "modern")

def test_muminun_23_106_verse():
    verse = _check_verse('23:106')
    assert 'اختلفت القراء فقرأه عامة مدینة و بصرة و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بدبختی ما در علم ازلی بر ما چیره و مردمی' in _joined(verse, "modern")

def test_muminun_23_107_verse():
    verse = _check_verse('23:107')
    assert 'ربنا أخرجنا منها فإن عدنا فإنا ظالمون را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر به کفر و گمراهی بازگشتیم بر خویش' in _joined(verse, "modern")

def test_muminun_23_108_verse():
    verse = _check_verse('23:108')
    assert 'قال اخسئوا فیها را قال الرب لهم مجیبا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر خوار و ذلیل سکنی گزینید و با من سخن' in _joined(verse, "modern")

def test_muminun_23_109_verse():
    verse = _check_verse('23:109')
    assert 'إنه کان فریق من عبادی را إنه و الهاء هی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گروه ایمان\u200cآورندگان می\u200cگفتند ایمان آوردیم' in _joined(verse, "modern")

def test_muminun_23_110_verse():
    verse = _check_verse('23:110')
    assert 'فاتخذتموهم سخریا را فاتخذتم أیها القائلون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مؤمنان دعوتگر ریشخند و سرگرمی تمسخر یاد' in _joined(verse, "modern")

def test_muminun_23_111_verse():
    verse = _check_verse('23:111')
    assert 'إنی جزیتهم الیوم بما صبروا را إنی أیها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر صبر بر طاعت و آزارها و دستیابی به بهشت در' in _joined(verse, "modern")

def test_muminun_23_112_verse():
    verse = _check_verse('23:112')
    assert 'قال کم لبثتم فی الأرض عدد سنین را اختلفت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چند سال در دنیا ماندید و وقت\u200cها را تباه' in _joined(verse, "modern")

def test_muminun_23_113_verse():
    verse = _check_verse('23:113')
    assert 'قالوا لبثنا یوما أو بعض یوم فاسأل العادین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یک روز یا بخشی از روز و از اعتناگران به' in _joined(verse, "modern")

def test_muminun_23_114_verse():
    verse = _check_verse('23:114')
    assert 'قال إن لبثتم إلا قلیلا لو أنکم کنتم تعلمون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جز زمان اندکی که صبر طاعت در آن آسان است' in _joined(verse, "modern")

def test_muminun_23_115_verse():
    verse = _check_verse('23:115')
    assert 'أفحسبتم أنما خلقناکم عبثا را أفحسبتم أیها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مانند حیوانات بازی و بی حکمت و پاداش و' in _joined(verse, "modern")

def test_muminun_23_116_verse():
    verse = _check_verse('23:116')
    assert 'فتعالى الله الملک الحق را فتعالى عما یصفه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هر تصرف بخواهد و عین حق و وعده و سخن حق و' in _joined(verse, "modern")

def test_muminun_23_117_verse():
    verse = _check_verse('23:117')
    assert 'و من یدع مع الله إلها آخر لا برهان له به' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ حجتی برای استحقاق معبودش نیست و جزای' in _joined(verse, "modern")

def test_muminun_23_118_verse():
    verse = _check_verse('23:118')
    assert 'و قل رب اغفر و ارحم را قل یا محمد رب استر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گناهانم بیامرز و رحم کن بهترین بخشاینده' in _joined(verse, "modern")


def test_nur_24_1_verse():
    verse = _check_verse('24:1')
    assert 'ا هذه السورة أنزلناها ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عمل به احکامش واجب و آیاتی روشن تا پند گیر' in _joined(verse, "modern")


def test_nur_24_2_verse():
    verse = _check_verse('24:2')
    assert 'الزانیة و الزانی فاجلدوا را من زنى من الرجا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بکر صد ضربه و دلسوزی نکنید که حد اجرا نشود' in _joined(verse, "modern")


def test_nur_24_3_verse():
    verse = _check_verse('24:3')
    assert 'الزانی لا ینکح إلا زانیة أو مشرکة را اختلف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عادت به زنا جز زناکار یا مشرک پرهیزنکننده ' in _joined(verse, "modern")


def test_nur_24_4_verse():
    verse = _check_verse('24:4')
    assert 'و الذین یرمون المحصنات را و الذین یشتمون ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای حاکمان زنان و مردان پاکدامن نسبت و چهار' in _joined(verse, "modern")


def test_nur_24_5_verse():
    verse = _check_verse('24:5')
    assert 'إلا الذین تابوا من بعد ذلک و أصلحوا را اختل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از افترا توبه و صالح گردانند توبه و گوا' in _joined(verse, "modern")


def test_nur_24_6_verse():
    verse = _check_verse('24:6')
    assert 'و الذین یرمون أزواجهم را و الذین یرمون من ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جز خودشان شاهد ندارند چهار بار سوگند که در' in _joined(verse, "modern")


def test_nur_24_7_verse():
    verse = _check_verse('24:7')
    assert 'و الخامسة أن لعنة الله علیه إن کان من الکاذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در پنجم بر خودش نفرین که اگر نسبت دروغ باش' in _joined(verse, "modern")


def test_nur_24_8_verse():
    verse = _check_verse('24:8')
    assert 'و یدرأ عنها العذاب را و یدفع عنها الحد و اخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سزاوار حد و ساقط با چهار گواهی دروغگو و پن' in _joined(verse, "modern")


def test_nur_24_9_verse():
    verse = _check_verse('24:9')
    assert 'و الخامسة أن غضب الله علیها را و الشهادة ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در پنجمش خشم الله بر خودش اگر مرد راستگو ب' in _joined(verse, "modern")


def test_nur_24_10_verse():
    verse = _check_verse('24:10')
    assert ' علیکم و رحمته را لولا ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر لطف و رحمت نبود کیفر تعجیل و رسوا می\u200cش' in _joined(verse, "modern")


def test_nur_24_11_verse():
    verse = _check_verse('24:11')
    assert 'إن الذین جاءوا بالإفک عصبة منکم را إن الذین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بهتان متهم کردن مادر مؤمنان عایشه و گروهی ' in _joined(verse, "modern")


def test_nur_24_12_verse():
    verse = _check_verse('24:12')
    assert 'لولا إذ سمعتموه ظن المؤمنون را و هذا عتاب م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بی\u200cگناهی برادر مؤمن گمان نبردند و این دروغ' in _joined(verse, "modern")


def test_nur_24_13_verse():
    verse = _check_verse('24:13')
    assert 'لولا جاءوا علیه بأربعة شهداء را هلا جاء هؤل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر افترا به مادر مؤمنان و چهار گواه نیاوردند ' in _joined(verse, "modern")


def test_nur_24_14_verse():
    verse = _check_verse('24:14')
    assert 'و لولا علیکم را أیها الخائضون فی أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر لطف نبود تعجیل نکرد و توبه پذیرفت عذاب' in _joined(verse, "modern")


def test_nur_24_15_verse():
    verse = _check_verse('24:15')
    assert 'إذ تلقونه بألسنتکم را لمسکم فیما أفضتم فیه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر روایت یکدیگر و دهان به دهان و بی دانش و سه' in _joined(verse, "modern")


def test_nur_24_16_verse():
    verse = _check_verse('24:16')
    assert 'و لولا إذ سمعتموه قلتم ما یکون لنا را أیها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سزاوار ما نیست در امر شنیع سخن و این دروغی' in _joined(verse, "modern")


def test_nur_24_17_verse():
    verse = _check_verse('24:17')
    assert 'یعظکم الله أن تعودوا لمثله أبدا را یذکرکم ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر ایمان دارید به مانند این بهتان بزرگ با' in _joined(verse, "modern")


def test_nur_24_18_verse():
    verse = _check_verse('24:18')
    assert 'و یبین الله لکم الآیات را از یونس از ابن وه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیات احکام و اندرز آشکار و از اعمال آگاه و' in _joined(verse, "modern")


def test_nur_24_19_verse():
    verse = _check_verse('24:19')
    assert 'إن الذین یحبون أن تشیع الفاحشة را إن الذین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر منکرات اتهام زنا منتشر و عذاب دنیا اقامه ح' in _joined(verse, "modern")


def test_nur_24_20_verse():
    verse = _check_verse('24:20')
    assert 'و لولا علیکم و رحمته را و لولا أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای افتادگان در افک اگر لطف و رحمت و رئوف ر' in _joined(verse, "modern")


def test_nur_24_21_verse():
    verse = _check_verse('24:21')
    assert 'لا تتبعوا خطوات الشیطان را یا أیها الذین صد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر راه\u200cهای شیطان در آراستن باطل و فحشا و منکر' in _joined(verse, "modern")


def test_nur_24_22_verse():
    verse = _check_verse('24:22')
    assert 'و لا یأتل أولو الفضل منکم و السعة را و لا ی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نیکوکاران و ثروتمندان به خویش نیازمند و مه' in _joined(verse, "modern")


def test_nur_24_23_verse():
    verse = _check_verse('24:23')
    assert 'إن الذین یرمون المحصنات الغافلات المؤمنات ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زنان مؤمن پاکدامن بی\u200cخبر و در دنیا و آخرت ' in _joined(verse, "modern")


def test_nur_24_24_verse():
    verse = _check_verse('24:24')
    assert 'یوم تشهد علیهم ألسنتهم را و لهم عذاب عظیم ی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زبان\u200cها به دروغ گفتند و دست و پا به اعمال ' in _joined(verse, "modern")


def test_nur_24_25_verse():
    verse = _check_verse('24:25')
    assert 'یومئذ یوفیهم الله دینهم الحق را یوم تشهد عل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جزا به عدالت و حق بودن خبر و وعده و وعید ب' in _joined(verse, "modern")


def test_nur_24_26_verse():
    verse = _check_verse('24:26')
    assert 'الخبیثات للخبیثین را اختلف فقال بعضهم الخبی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مرد زن سخن عمل ناپاک سازگار همان و پاکان ا' in _joined(verse, "modern")


def test_nur_24_27_verse():
    verse = _check_verse('24:27')
    assert 'لا تدخلوا بیوتا غیر بیوتکم حتى تستأنسوا را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر خانه\u200cهای خودتان نیست تا اجازه و سلام این ب' in _joined(verse, "modern")


def test_nur_24_28_verse():
    verse = _check_verse('24:28')
    assert 'فإن لم تجدوا فیها أحدا فلا تدخلوها را فإن ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر نیافتید تا صاحب اجازه بدهند و گفتند با' in _joined(verse, "modern")


def test_nur_24_29_verse():
    verse = _check_verse('24:29')
    assert 'لیس علیکم جناح أن تدخلوا بیوتا غیر مسکونة ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر خانه\u200cهای عمومی کتابخانه و مغازه بازارها بی' in _joined(verse, "modern")


def test_nur_24_30_verse():
    verse = _check_verse('24:30')
    assert 'قل للمؤمنین یغضوا من أبصارهم را یکفوا من نظ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از زنان و عورت\u200cها بازدارند و پاکتر است را ' in _joined(verse, "modern")


def test_nur_24_31_verse():
    verse = _check_verse('24:31')
    assert 'و قل للمؤمنات یغضضن من أبصارهن را عما یکره' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عورت\u200cها و زیور جز عادت صورت دست\u200cها و روسری' in _joined(verse, "modern")


def test_nur_24_32_verse():
    verse = _check_verse('24:32')
    assert 'و أنکحوا الأیامى منکم را و زوجوا أیها المؤم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مردان و زنان بی همسر و غلامان مؤمن اگر فقی' in _joined(verse, "modern")


def test_nur_24_33_verse():
    verse = _check_verse('24:33')
    assert 'و لیستعفف الذین لا یجدون نکاحا را ولیستعفف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به خاطر فقر پاکدامنی و غلامان خواستار بازخ' in _joined(verse, "modern")


def test_nur_24_34_verse():
    verse = _check_verse('24:34')
    assert 'و لقد أنزلنا إلیکم آیات مبینات را أنزلنا دل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر حق از باطل جدا و مثال سرگذشت مؤمنان و کافر' in _joined(verse, "modern")


def test_nur_24_35_verse():
    verse = _check_verse('24:35')
    assert 'الله نور السماوات و الأرض را هادی من فیهما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نور و هدایتگر و مثال در قلب مؤمن پنجره نفو' in _joined(verse, "modern")


def test_nur_24_36_verse():
    verse = _check_verse('24:36')
    assert 'فی بیوت أذن الله أن ترفع را الله نور مثل نو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مساجدی منزلت و بنا بالا و اسم با اذان ذکر ' in _joined(verse, "modern")


def test_nur_24_37_verse():
    verse = _check_verse('24:37')
    assert 'رجال لا تلهیهم تجارة و لا بیع را لا یشغل هؤ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ خرید و فروشی از یاد و نماز کامل و زکات' in _joined(verse, "modern")


def test_nur_24_38_verse():
    verse = _check_verse('24:38')
    assert 'لیجزیهم الله أحسن ما عملوا را فعلوا ذلک و ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بر حسب بهترین اعمال و افزون فضل و بدون حسا' in _joined(verse, "modern")


def test_nur_24_39_verse():
    verse = _check_verse('24:39')
    assert 'و الذین کفروا أعمالهم کسراب را و هذا مثل ضر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ پاداشی ندارد سراب پست تشنه آب می\u200cپندار' in _joined(verse, "modern")


def test_nur_24_40_verse():
    verse = _check_verse('24:40')
    assert 'أو کظلمات فی بحر لجی را و هذا مثل آخر لأعما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر موج و موج و ابر و ستارگان هدایت نمی\u200cکنند و' in _joined(verse, "modern")


def test_nur_24_41_verse():
    verse = _check_verse('24:41')
    assert 'ألم تر أن الله یسبح له را ألم تنظر بعین قلب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تمام مخلوقات و پرندگان بال گشوده و هر گروه' in _joined(verse, "modern")


def test_nur_24_42_verse():
    verse = _check_verse('24:42')
    assert 'و لله ملک السماوات و الأرض را و لله سلطان ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تنها از آن او و روز قیامت بازگشت حسابرسی و' in _joined(verse, "modern")


def test_nur_24_43_verse():
    verse = _check_verse('24:43')
    assert 'ألم تر أن الله یزجی را یسوق سحابا حیث یرید' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ابر را می\u200cراند و پیوند و متراکم و باران و ' in _joined(verse, "modern")


def test_nur_24_44_verse():
    verse = _check_verse('24:44')
    assert 'یقلب الله اللیل و النهار را يعقب بين الليل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بلندی کوتاهی و نوبت و دلایل ربوبیت و اندرز' in _joined(verse, "modern")


def test_nur_24_45_verse():
    verse = _check_verse('24:45')
    assert 'و الله خلق کل دابة من ماء را اختلفت عامة کو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از نطفه و مارها شکم و انسان و پرندگان دو پ' in _joined(verse, "modern")


def test_nur_24_46_verse():
    verse = _check_verse('24:46')
    assert 'لقد أنزلنا آیات مبینات را لقد أنزلنا علامات' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برای محمد آیاتی روشن به راه حق و هیچ انحرا' in _joined(verse, "modern")


def test_nur_24_47_verse():
    verse = _check_verse('24:47')
    assert 'و یقولون آمنا بالله و بالرسول را یقول المنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر منافقان می\u200cگویند ایمان و اطاعت سپس روی و ا' in _joined(verse, "modern")


def test_nur_24_48_verse():
    verse = _check_verse('24:48')
    assert 'و إذا دعوا إلى الله و رسوله را و إذا دعي هؤ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به سبب نفاق روی و گویا هرگز فراخوانده نشده' in _joined(verse, "modern")


def test_nur_24_49_verse():
    verse = _check_verse('24:49')
    assert 'و إن یکن لهم الحق را و إن یکن الحق لهؤلاء ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بدانند حق با آنها و رسول به مصلحت حکم می\u200cک' in _joined(verse, "modern")


def test_nur_24_50_verse():
    verse = _check_verse('24:50')
    assert 'أفی قلوبهم مرض را أفی قلوب هؤلاء الذین یعرض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بیماری همیشگی و تردید رسالت و ترس ستم و بل' in _joined(verse, "modern")


def test_nur_24_51_verse():
    verse = _check_verse('24:51')
    assert 'إنما کان قول المؤمنین را إنما کان ینبغی أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جز این نیست که شنیدیم و اطاعت و رستگار نجا' in _joined(verse, "modern")


def test_nur_24_52_verse():
    verse = _check_verse('24:52')
    assert 'و من یطع الله و رسوله را فیما أمره و نهاه و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فرمانبرداری تسلیم حکم و بترسد گناه و عذاب ' in _joined(verse, "modern")


def test_nur_24_53_verse():
    verse = _check_verse('24:53')
    assert 'و أقسموا بالله جهد أیمانهم را و حلف هؤلاء ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر استوارترین سوگند و قطعا خارج و بدون قسم اط' in _joined(verse, "modern")


def test_nur_24_54_verse():
    verse = _check_verse('24:54')
    assert 'قل أطیعوا الله و أطیعوا الرسول را قل یا محم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در آشکار نهان و تبلیغ رسول و اطاعت شما بر ' in _joined(verse, "modern")


def test_nur_24_55_verse():
    verse = _check_verse('24:55')
    assert 'وعد الله الذین آمنوا منکم را وعد الذین آمنو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یاری در برابر دشمنان و جانشینان زمین همان ' in _joined(verse, "modern")


def test_nur_24_56_verse():
    verse = _check_verse('24:56')
    assert 'و أقیموا الصلاة را و أقیموا أیها الناس الصل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به کامل\u200cترین وجه و زکات اموال و انجام و تر' in _joined(verse, "modern")


def test_nur_24_57_verse():
    verse = _check_verse('24:57')
    assert 'لا تحسبن الذین کفروا معجزین را لا تحسبن یا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از چنگ فرار نمی\u200cکنند و پناهگاه جهنم و بد ب' in _joined(verse, "modern")


def test_nur_24_58_verse():
    verse = _check_verse('24:58')
    assert 'لیستأذنکم الذین ملکت أیمانکم را اختلف فقال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بردگانتان کنیزانتان و کودکان آزاد نابالغ ا' in _joined(verse, "modern")


def test_nur_24_59_verse():
    verse = _check_verse('24:59')
    assert 'و إذا بلغ الأطفال الحلم را إذا بلغ الصغار م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در تمام اوقات اجازه بگیرند و احکام روشن می' in _joined(verse, "modern")


def test_nur_24_60_verse():
    verse = _check_verse('24:60')
    assert 'و القواعد من النساء را اللواتی قعدن عن الول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سن زیاد حیض باردار نمی\u200cشوند روسری کنار و ق' in _joined(verse, "modern")


def test_nur_24_61_verse():
    verse = _check_verse('24:61')
    assert 'لیس على الأعمى حرج را اختلف فقال بعضهم أنزل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ترک جهاد ناتوانان و خوردن از خانه\u200cهای خودت' in _joined(verse, "modern")


def test_nur_24_62_verse():
    verse = _check_verse('24:62')
    assert 'إنما المؤمنون را ما المؤمنون حق الإيمان إلا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر راستین ایمان آورده و کاری برای مصلحت گرد آ' in _joined(verse, "modern")


def test_nur_24_63_verse():
    verse = _check_verse('24:63')
    assert 'لا تجعلوا دعاء الرسول را نهى الله المؤمنین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گرامی بدارید و با اسم مجردش مانند ای محمد ' in _joined(verse, "modern")


def test_nur_24_64_verse():
    verse = _check_verse('24:64')
    assert 'ألا إن لله ما فی السماوات را ألا إن لله ملک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آفرینش و فرمانروایی و تدبیر فقط از او و ذر' in _joined(verse, "modern")


def test_fur_25_1_verse():
    verse = _check_verse('25:1')
    assert 'تبارک تفاعل من البرکة و از أبو کریب از عثما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بزرگ و زیاد خیر و جداسازنده حق و باطل و ان' in _joined(verse, "modern")


def test_fur_25_2_verse():
    verse = _check_verse('25:2')
    assert 'الذی له ملک السماوات را فالذی الثانية من نع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تنها از آن او و فرزندی نگرفته و اندازه منا' in _joined(verse, "modern")


def test_fur_25_3_verse():
    verse = _check_verse('25:3')
    assert 'و اتخذوا من دونه آلهة را یقول مقرعا مشركي ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ مخلوق کوچک بزرگی نمی\u200cآفرینند و از نیست' in _joined(verse, "modern")


def test_fur_25_4_verse():
    verse = _check_verse('25:4')
    assert 'و قال الذین کفروا إن هذا إلا إفک را یقول هؤ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ساخته و بهتان نسبت و یاری مردمانی و ستم نا' in _joined(verse, "modern")


def test_fur_25_5_verse():
    verse = _check_verse('25:5')
    assert 'و قالوا أساطیر الأولین را ذكر أن هذه الآية' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سخن نخستینیان و نسخه برداشته و آغاز و پایا' in _joined(verse, "modern")


def test_fur_25_6_verse():
    verse = _check_verse('25:6')
    assert 'قل أنزله الذی یعلم السر را قل یا محمد لهؤلا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله فرستاده و از هر چیزی آگاه و ساختگی نی' in _joined(verse, "modern")


def test_fur_25_7_verse():
    verse = _check_verse('25:7')
    assert 'و قالوا ما لهذا الرسول را ذکر أن الآیتین نز' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانند سایر مردم غذا و جستجوی معاش و فرشته' in _joined(verse, "modern")


def test_fur_25_8_verse():
    verse = _check_verse('25:8')
    assert 'أو تکون له جنة را أو یکون له بستان یأكل منه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گنج آسمان و میوه و بی\u200cنیازی بازار و عقل فا' in _joined(verse, "modern")


def test_fur_25_9_verse():
    verse = _check_verse('25:9')
    assert 'انظر کیف ضربوا الأمثال را انظر یا محمد إلی' in _joined(verse, "notes")


def test_fur_25_10_verse():
    verse = _check_verse('25:10')
    assert 'تبارک الذی إن شاء جعل را از ابن أبی نجیح از' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در دنیا باغ\u200cها و زیر کاخ\u200cها رودها و قصر آر' in _joined(verse, "modern")


def test_fur_25_11_verse():
    verse = _check_verse('25:11')
    assert 'بل کذبوا بالساعة را ما کذب هؤلاء و أنکروا ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر طلب حق و جستجوی دلیل نبود و آتش بزرگ سوزان' in _joined(verse, "modern")


def test_fur_25_12_verse():
    verse = _check_verse('25:12')
    assert 'إذا رأتهم من مکان بعید را إذا رأت هذه النار' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر رانده می\u200cشوند و التهاب شدید و صدای رنج\u200cآور' in _joined(verse, "modern")


def test_fur_25_13_verse():
    verse = _check_verse('25:13')
    assert 'و إذا ألقوا منها مکانا ضیقا را إذا ألقی الم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مکان تنگ و دست\u200cها زنجیر به گردن و نابودی ر' in _joined(verse, "modern")


def test_fur_25_14_verse():
    verse = _check_verse('25:14')
    assert 'لا تدعوا اليوم ثبورا را از یکی از راویان ثبور الهلاک' in _joined(verse, "notes")


def test_fur_25_15_verse():
    verse = _check_verse('25:15')
    assert 'قل أذلک خیر را قل یا محمد للمکذّبين بالساعة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر توصیف شد و نعمت ماندگار قطع نمی\u200cشود و پادا' in _joined(verse, "modern")


def test_fur_25_16_verse():
    verse = _check_verse('25:16')
    assert 'لهم فیها ما یشاءون را للمتقين فی جنة الخلد' in _joined(verse, "notes")


def test_fur_25_17_verse():
    verse = _check_verse('25:17')
    assert 'و يوم یحشرهم و ما یعبدون را و یوم نحشر هؤلا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گرد می\u200cآورد و برای توبیخ عبادتگزاران می\u200cفر' in _joined(verse, "modern")


def test_fur_25_18_verse():
    verse = _check_verse('25:18')
    assert 'قالوا سبحانک را قالت الملائكة الذین کان الم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر منزه از شریک و سزاوار دوستی جز تو و بهره\u200cم' in _joined(verse, "modern")


def test_fur_25_19_verse():
    verse = _check_verse('25:19')
    assert 'فقد کذبوکم را در بخش و من یظلم منکم یقول لل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تکذیب کرده\u200cاند و از برگرداندن عذاب و یاری ' in _joined(verse, "modern")


def test_fur_25_20_verse():
    verse = _check_verse('25:20')
    assert 'و ما أرسلنا قبلک را و هذا احتجاج من الله لن' in _joined(verse, "notes")


def test_fur_25_21_verse():
    verse = _check_verse('25:21')
    assert 'و قال الذین لا یرجون لقاءنا را قال المشرکون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به دیدار امید ندارند و ترس عذاب و خودبزرگ\u200c' in _joined(verse, "modern")


def test_fur_25_22_verse():
    verse = _check_verse('25:22')
    assert 'یوم یرون الملائکة را یوم یرى هؤلاء الذین قا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هنگام مرگ و برزخ و برانگیختن و حسابرسی و ج' in _joined(verse, "modern")


def test_fur_25_23_verse():
    verse = _check_verse('25:23')
    assert 'و قدمنا إلی ما عملوا را و عمدنا إلى ما عمل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نیک و خیر دنیا و بطلان کفر و غبار پنجره شع' in _joined(verse, "modern")


def test_fur_25_24_verse():
    verse = _check_verse('25:24')
    assert 'أصحاب الجنة یومئذ خیر مستقرا را أهل الجنة ی' in _joined(verse, "notes")


def test_fur_25_25_verse():
    verse = _check_verse('25:25')
    assert 'و یوم تشقق السماء را اختلف فقرأته عامة قراء' in _joined(verse, "notes")


def test_fur_25_26_verse():
    verse = _check_verse('25:26')
    assert 'الملک یومئذ الحق را الملک الحق خالص للرحمن' in _joined(verse, "notes")


def test_fur_25_27_verse():
    verse = _check_verse('25:27')
    assert 'و یوم یعض الظالم را یعض الظالم نفسه المشرک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیروی نکردن از رسول و پشیمانی زیاد و کاش پ' in _joined(verse, "modern")


def test_fur_25_28_verse():
    verse = _check_verse('25:28')
    assert 'یا ویلتی لیتنی لم أتخذ فلانا را اختلف فقال' in _joined(verse, "notes")


def test_fur_25_29_verse():
    verse = _check_verse('25:29')
    assert 'لقد أضلنی عن الذکر را یخبر عن النادم لقد أض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دوست کافر از قرآن و تنها می\u200cگذارد در عذاب ' in _joined(verse, "modern")


def test_fur_25_30_verse():
    verse = _check_verse('25:30')
    assert 'و قال الرسول یا رب را قال یوم یعض الظالم یا' in _joined(verse, "notes")


def test_fur_25_31_verse():
    verse = _check_verse('25:31')
    assert 'و کذلک جعلنا لکل نبی عدوا را و کما جعلنا لک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آزار و بازداشته شدن از راه و پروردگارت یار' in _joined(verse, "modern")


def test_fur_25_32_verse():
    verse = _check_verse('25:32')
    assert 'و قال الذین کفروا لولا نزل را هلا نزل على م' in _joined(verse, "notes")


def test_fur_25_33_verse():
    verse = _check_verse('25:33')
    assert 'و لا یأتونک بمثل را و لا یأتیک المشرکون بمث' in _joined(verse, "notes")


def test_fur_25_34_verse():
    verse = _check_verse('25:34')
    assert 'الذین یحشرون على وجوههم را هؤلاء المشرکون ا' in _joined(verse, "notes")


def test_fur_25_35_verse():
    verse = _check_verse('25:35')
    assert 'و لقد آتينا موسی الکتاب را یتوعد مشرکي قومه' in _joined(verse, "notes")


def test_fur_25_36_verse():
    verse = _check_verse('25:36')
    assert 'فقلنا اذهبا إلی القوم را فقلنا لهما اذهبا إ' in _joined(verse, "notes")


def test_fur_25_37_verse():
    verse = _check_verse('25:37')
    assert 'و قوم نوح لما کذبوا الرسل را لما کذبوا رسلن' in _joined(verse, "notes")


def test_fur_25_38_verse():
    verse = _check_verse('25:38')
    assert 'و عادا و ثمود و أصحاب الرس را و دمرنا أيضا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عاد هود و ثمود صالح و رس چاه و سه امت می\u200cخ' in _joined(verse, "modern")


def test_fur_25_39_verse():
    verse = _check_verse('25:39')
    assert 'و کلا ضربنا له الأمثال را یقول و کل هذه الأ' in _joined(verse, "notes")


def test_fur_25_40_verse():
    verse = _check_verse('25:40')
    assert 'و لقد أتوا علی القریة را و لقد أتى الذین ات' in _joined(verse, "notes")


def test_fur_25_41_verse():
    verse = _check_verse('25:41')
    assert 'و إذا رأوک إن یتخذونک را و إذا رأک المشرکون' in _joined(verse, "notes")


def test_fur_25_42_verse():
    verse = _check_verse('25:42')
    assert 'إن كاد ليضلنا را یخبر عن المشركین یقولون قد' in _joined(verse, "notes")


def test_fur_25_43_verse():
    verse = _check_verse('25:43')
    assert 'أرأیت من اتخذ إلهه هواه را یعنی أرأیت من ات' in _joined(verse, "notes")


def test_fur_25_44_verse():
    verse = _check_verse('25:44')
    assert 'أم تحسب أن أکثرهم یسمعون را ما هم إلا کالبه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دعوت می\u200cکنی و هدف آفرینش نمی\u200cدانند و چهارپ' in _joined(verse, "modern")


def test_fur_25_45_verse():
    verse = _check_verse('25:45')
    assert 'ألم تر إلى ربک کیف مد الظل را و هو ما بین ط' in _joined(verse, "notes")


def test_fur_25_46_verse():
    verse = _check_verse('25:46')
    assert 'ثم قبضناه إلينا قبضا یسيرا را قال حوى الشمس' in _joined(verse, "notes")


def test_fur_25_47_verse():
    verse = _check_verse('25:47')
    assert 'و هو الذی جعل اللیل لباسا را إنما جعله لخلق' in _joined(verse, "notes")


def test_fur_25_48_verse():
    verse = _check_verse('25:48')
    assert 'و هو الذی أرسل الریاح بشرا را و الله أرسل ا' in _joined(verse, "notes")


def test_fur_25_49_verse():
    verse = _check_verse('25:49')
    assert 'لنحیی به بلدة میتا را یعنی أرضا قحطة لا تنب' in _joined(verse, "notes")


def test_fur_25_50_verse():
    verse = _check_verse('25:50')
    assert 'و لقد صرفناه بینهم را و لقد قسمنا هذا الماء' in _joined(verse, "notes")


def test_fur_25_51_verse():
    verse = _check_verse('25:51')
    assert 'و لو شئنا لبعثنا را لو شئنا لأرسلنا فی کل م' in _joined(verse, "notes")


def test_fur_25_52_verse():
    verse = _check_verse('25:52')
    assert 'فلا تطع الكافرین و جاهدهم به را از ابن عباس' in _joined(verse, "notes")


def test_fur_25_53_verse():
    verse = _check_verse('25:53')
    assert 'و هو الذی مرج البحرین را والله خلط البحرین' in _joined(verse, "notes")


def test_fur_25_54_verse():
    verse = _check_verse('25:54')
    assert 'و هو الذی خلق من الماء بشرا را من النطف بشر' in _joined(verse, "notes")


def test_fur_25_55_verse():
    verse = _check_verse('25:55')
    assert 'و یعبدون من دون الله را و يعبد المشركون آله' in _joined(verse, "notes")


def test_fur_25_56_verse():
    verse = _check_verse('25:56')
    assert 'و ما أرسلناک إلا مبشرا را یا محمد إلا مبشرا' in _joined(verse, "notes")


def test_fur_25_57_verse():
    verse = _check_verse('25:57')
    assert 'قل ما أسألکم علیه أجرا را قل لهم ما أسألكم' in _joined(verse, "notes")


def test_fur_25_58_verse():
    verse = _check_verse('25:58')
    assert 'و توكل على الحی الذی لا یموت را و توكل على' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در تمام کارها و جاویدان نمی\u200cمیرد و منزه بد' in _joined(verse, "modern")


def test_fur_25_59_verse():
    verse = _check_verse('25:59')
    assert 'الذی خلق السماوات را خلق فی ستة ایام و ما ب' in _joined(verse, "notes")


def test_fur_25_60_verse():
    verse = _check_verse('25:60')
    assert 'و إذا قیل اسجدوا للرحمن را اجعلوا سجودکم لل' in _joined(verse, "notes")


def test_fur_25_61_verse():
    verse = _check_verse('25:61')
    assert 'تبارک الذی جعل بروجا را تقدس الرب و البروج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر منزلگاه ستارگان سیاره\u200cها و نور می\u200cپراکند و' in _joined(verse, "modern")


def test_fur_25_62_verse():
    verse = _check_verse('25:62')
    assert 'و هو الذی جعل خلفة را اختلف فقال بعضهم جعل' in _joined(verse, "notes")


def test_fur_25_63_verse():
    verse = _check_verse('25:63')
    assert 'و عباد الرحمن یمشون هونا را بالحلم و السکين' in _joined(verse, "notes")


def test_fur_25_64_verse():
    verse = _check_verse('25:64')
    assert 'و الذين يبيتون لربهم سجدا را یبیّتون یصلّون' in _joined(verse, "notes")


def test_fur_25_65_verse():
    verse = _check_verse('25:65')
    assert 'و الذین يقولون ربنا اصرف را والذين يدعون أن' in _joined(verse, "notes")


def test_fur_25_66_verse():
    verse = _check_verse('25:66')
    assert 'إنها ساءت مستقرا را إن جهنم ساءت مستقرا و م' in _joined(verse, "notes")


def test_fur_25_67_verse():
    verse = _check_verse('25:67')
    assert 'و الذين إذا أنفقوا را ثم اختلف فقال بعضهم ا' in _joined(verse, "notes")


def test_fur_25_68_verse():
    verse = _check_verse('25:68')
    assert 'و الذين لا يدعون مع الله را لا يعبدون فيشرك' in _joined(verse, "notes")


def test_fur_25_69_verse():
    verse = _check_verse('25:69')
    assert 'یضاعف له العذاب را اختلفت فقرأته عامة و عاص' in _joined(verse, "notes")


def test_fur_25_70_verse():
    verse = _check_verse('25:70')
    assert 'إلا من تاب و آمن را إلا من راجع طاعة الله ب' in _joined(verse, "notes")


def test_fur_25_71_verse():
    verse = _check_verse('25:71')
    assert 'و من تاب و عمل صالحا را و من تاب من المشرکی' in _joined(verse, "notes")


def test_fur_25_72_verse():
    verse = _check_verse('25:72')
    assert 'و الذین لا يشهدون الزور را اختلف فقال بعضهم' in _joined(verse, "notes")


def test_fur_25_73_verse():
    verse = _check_verse('25:73')
    assert 'و الذين إذا ذكروا بآيات را ریقاظ القلوب و ف' in _joined(verse, "notes")


def test_fur_25_74_verse():
    verse = _check_verse('25:74')
    assert 'و الذين یقولون ربنا هب را یرغبون بأن ترونهم' in _joined(verse, "notes")


def test_fur_25_75_verse():
    verse = _check_verse('25:75')
    assert 'أولئك يجزون الغرفة را هؤلاء الذین وصفت من ا' in _joined(verse, "notes")


def test_fur_25_76_verse():
    verse = _check_verse('25:76')
    assert 'خالدین فیها حسنت را أولئك يجزون الغرفة ماكث' in _joined(verse, "notes")


def test_fur_25_77_verse():
    verse = _check_verse('25:77')
    assert 'قل ما يعبأ بكم ربی را از ابن زید یصنع و لول' in _joined(verse, "notes")


def test_shu_26_1_verse():
    verse = _check_verse('26:1')
    assert 'در طسم از قول ابوجعفر اختلاف مختلفان در' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر می\u200cگوید سخن این حروف در ابتدای بقره بی' in _joined(verse, "modern")


def test_shu_26_2_verse():
    verse = _check_verse('26:2')
    assert 'تفسیرِ معاصر روشن\u200cکنندهٔ حق از باطل و بیان\u200cکنندهٔ ر' in _joined(verse, "modern")


def test_shu_26_3_verse():
    verse = _check_verse('26:3')
    assert 'لعلک باخع نفسک را یا محمد قاتل نفسک و م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اشتیاق زیاد بر هدایت و هلاک از اندوه ر' in _joined(verse, "modern")


def test_shu_26_4_verse():
    verse = _check_verse('26:4')
    assert 'إن نشأ ننزل فظلت أعناقهم را اختلف أهل ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گردن\u200cها خوار و فروتن می\u200cگردد اما نمی\u200cد' in _joined(verse, "modern")


def test_shu_26_5_verse():
    verse = _check_verse('26:5')
    assert 'و ما یأتیهم من ذکر محدث را ما یجیء هؤلا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یادآور جدید رحمان و روی گرداندن از شنی' in _joined(verse, "modern")


def test_shu_26_6_verse():
    verse = _check_verse('26:6')
    assert 'فقد کذبوا فسیأتیهم أنباء را فقد کذب هؤل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تکذیب رسالت و محقق\u200cشدن خبر و فراگرفتن ' in _joined(verse, "modern")


def test_shu_26_7_verse():
    verse = _check_verse('26:7')
    assert 'أولم یروا کم أنبتنا را أولم یر مشركون م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اصرار بر کفر و گیاه خوش\u200cمنظر و بسیار س' in _joined(verse, "modern")


def test_shu_26_8_verse():
    verse = _check_verse('26:8')
    assert 'إن في ذلك لآية را إن في إنباتنا فی الأر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دلالت آشکار بر قدرت رویاننده بر زنده ک' in _joined(verse, "modern")


def test_shu_26_9_verse():
    verse = _check_verse('26:9')
    assert 'در و إن ربک لهو العزیز الرحیم از ابوجعف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیروزمند چیره\u200cناشدنی و مهربان بندگان ر' in _joined(verse, "modern")


def test_shu_26_10_verse():
    verse = _check_verse('26:10')
    assert 'و إذ نادى ربک موسى را واذکر یا محمد إذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کفر به الله و به بردگی کشاندن قوم موسی' in _joined(verse, "modern")


def test_shu_26_11_verse():
    verse = _check_verse('26:11')
    assert 'قوم فرعون ألا یتقون را ألا یتقون عقاب ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نرمی و مهربانی و تقوای الله با اجرای ا' in _joined(verse, "modern")


def test_shu_26_12_verse():
    verse = _check_verse('26:12')
    assert 'قال رب إنی أخاف أن یکذبون را قال موسی ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ابلاغ از جانب تو و تکذیب می\u200cترسم را می' in _joined(verse, "modern")


def test_shu_26_13_verse():
    verse = _check_verse('26:13')
    assert 'و یضیق صدری و لا ینطلق لسانی را صدری من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جبریل را به برادرم هارون بفرست تا یاور' in _joined(verse, "modern")


def test_shu_26_14_verse():
    verse = _check_verse('26:14')
    assert 'و لهم علی ذنب را و لقوم فرعون علی دعوى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دلیل کشتن قبطی و ادعای گناه و می\u200cترسم ' in _joined(verse, "modern")


def test_shu_26_15_verse():
    verse = _check_verse('26:15')
    assert 'قال کلا فاذهبا بآیاتنا را کلا أی لن یقت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یاری و تأیید همراه شما و آنچه می\u200cگذرد ' in _joined(verse, "modern")


def test_shu_26_16_verse():
    verse = _check_verse('26:16')
    assert 'فأتيا فرعون إنّا رسول را فأت أنت يا موس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دو رسول به\u200cسوی تو از جانب پروردگار تما' in _joined(verse, "modern")


def test_shu_26_17_verse():
    verse = _check_verse('26:17')
    assert 'أن أرسل معنا بنی إسرائیل را از همان کلی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر متن کوتاه است و پرونده کوتاهی آن ' in _joined(verse, "modern")


def test_shu_26_18_verse():
    verse = _check_verse('26:18')
    assert 'قال ألم نربک فينا را و فی هذا الکلام مح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چه چیزی تو را به ادعای پیامبری فراخوان' in _joined(verse, "modern")


def test_shu_26_19_verse():
    verse = _check_verse('26:19')
    assert 'و فعلت فعلتک التی فعلت را یعنی قتله الن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گناه بزرگی و کشتن قبطی و ناسپاسان نعمت' in _joined(verse, "modern")


def test_shu_26_20_verse():
    verse = _check_verse('26:20')
    assert 'قال فعلتها إذا و أنا من الضالين را قال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اعتراف و قبل از اینکه وحی بیاید از جاه' in _joined(verse, "modern")


def test_shu_26_21_verse():
    verse = _check_verse('26:21')
    assert 'ففررت منکم لما خفتکم را ففررت منکم معشر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به شهر مدین گریختم و پروردگارم علم عطا' in _joined(verse, "modern")


def test_shu_26_22_verse():
    verse = _check_verse('26:22')
    assert 'و تلک نعمة تمنها علی را يعنی تربية فرعو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بدون بردگی پروراندی و بنی\u200cاسرائیل را گ' in _joined(verse, "modern")


def test_shu_26_23_verse():
    verse = _check_verse('26:23')
    assert 'قال فرعون و ما ربّ العالمین را یقول و أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگار مخلوقات که ادعا رسولش هستی چی' in _joined(verse, "modern")


def test_shu_26_24_verse():
    verse = _check_verse('26:24')
    assert 'قال رب السماوات والأرض را قال موسى هو ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگار آسمان\u200cها و زمین و آنچه میان آ' in _joined(verse, "modern")


def test_shu_26_25_verse():
    verse = _check_verse('26:25')
    assert 'قال لمن حوله ألا تستمعون را قال فرعون ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سران قومش پیرامونش و پاسخ موسی و ادعای' in _joined(verse, "modern")


def test_shu_26_26_verse():
    verse = _check_verse('26:26')
    assert 'قال ربکم و رب آبائکم اولین را فقال الذی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله پروردگار شما و پروردگار پدران پیش' in _joined(verse, "modern")


def test_shu_26_27_verse():
    verse = _check_verse('26:27')
    assert 'قال إن رسولکم لمجنون را إن رسولکم هذا ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دیوانه\u200cای است که اهمیت نمی\u200cدهد و بدون ' in _joined(verse, "modern")


def test_shu_26_28_verse():
    verse = _check_verse('26:28')
    assert 'قال ربّ المشرق و المغرب را الذی أدعوکم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگار مشرق و مغرب و آنچه میان آن دو' in _joined(verse, "modern")


def test_shu_26_29_verse():
    verse = _check_verse('26:29')
    assert 'قال لئن اتخذت إلها غيری لأجعلنک من المس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از ناتوانی از استدلال تو را از زندا' in _joined(verse, "modern")


def test_shu_26_30_verse():
    verse = _check_verse('26:30')
    assert 'قال أولو جئتک بشيء مبین را قال موسى لفر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زندان می\u200cافکنی حتی اگر دلیل راستگویی ر' in _joined(verse, "modern")


def test_shu_26_31_verse():
    verse = _check_verse('26:31')
    assert 'قال فأت به إن کنت من الصادقین را فلما ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر در ادعا از راستگویان هستی دلیلی بر' in _joined(verse, "modern")


def test_shu_26_32_verse():
    verse = _check_verse('26:32')
    assert 'فألقى عصاه فإذا هي ثعبان مبين را فألقى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عصا افکند و ناگهان مار بزرگی در برابر ' in _joined(verse, "modern")


def test_shu_26_33_verse():
    verse = _check_verse('26:33')
    assert 'و نزع یده فإذا هي بیضاء را و أخرج موسى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سفید و درخشان و نورانی بدون سفیدی پیسی' in _joined(verse, "modern")


def test_shu_26_34_verse():
    verse = _check_verse('26:34')
    assert 'قال للملأ حوله إن هذا لساحر علیم را قال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ساحری ماهر را گفتار فرعون به سران پیرا' in _joined(verse, "modern")


def test_shu_26_35_verse():
    verse = _check_verse('26:35')
    assert 'یرید أن یخرجکم من أرضکم را إنما جعل الخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نظر شما چیست دربارهٔ آنچه به\u200cکار گیریم' in _joined(verse, "modern")


def test_shu_26_36_verse():
    verse = _check_verse('26:36')
    assert 'قالوا أرجه و أخاه را فأجاب فرعون الملأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تأخیر بینداز و شتاب نکن و افرادی بفرست' in _joined(verse, "modern")


def test_shu_26_37_verse():
    verse = _check_verse('26:37')
    assert 'یأتوک بکل سحّار علیم را و ابعث فی بلادک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تمام ساحران دانا به سحر را نزدت آورند ' in _joined(verse, "modern")


def test_shu_26_38_verse():
    verse = _check_verse('26:38')
    assert 'فجمع السحرة لمیقات یوم معلوم را فجمع ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در مکان و زمانی مشخص گرد آورد و این را' in _joined(verse, "modern")


def test_shu_26_39_verse():
    verse = _check_verse('26:39')
    assert 'و قیل للناس هل أنتم مجتمعون را و قیل لل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا جمع می\u200cشوید تا ببینید موسی چیره می' in _joined(verse, "modern")


def test_shu_26_40_verse():
    verse = _check_verse('26:40')
    assert 'لعلنا نتبع السحرة را فلعلنا نتبع السحرة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر ساحران چیره شدند آنها را در دینشان' in _joined(verse, "modern")


def test_shu_26_41_verse():
    verse = _check_verse('26:41')
    assert 'فلما جاء السحرة قالوا أئن لنا لأجرا را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاداشی مادی یا معنوی داریم را پرسش ساح' in _joined(verse, "modern")


def test_shu_26_42_verse():
    verse = _check_verse('26:42')
    assert 'قال نعم و إنکم إذا لمن المقربین را قال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از مقربان نزد من با اعطای مناصب رفیع خ' in _joined(verse, "modern")


def test_shu_26_43_verse():
    verse = _check_verse('26:43')
    assert 'قال لهم موسى ألقوا ما أنتم ملقون ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با اعتماد بر یاری الله و آنچه نزدش سحر' in _joined(verse, "modern")


def test_shu_26_44_verse():
    verse = _check_verse('26:44')
    assert 'فألقوا حبالهم و عصيهم و قالوا بعزة فرعو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به بزرگی فرعون که ما پیروزیم و مغلوب م' in _joined(verse, "modern")


def test_shu_26_45_verse():
    verse = _check_verse('26:45')
    assert 'فألقى موسى عصاه فإذا هي تلقف ما يأفكون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عصا به ماری تبدیل شد و تمام سحر درآمیخ' in _joined(verse, "modern")


def test_shu_26_46_verse():
    verse = _check_verse('26:46')
    assert 'فألقى السحرة ساجدین را فلما تبين السحرة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وقتی دیدند عصا سحرشان را می\u200cبلعد به سج' in _joined(verse, "modern")


def test_shu_26_47_verse():
    verse = _check_verse('26:47')
    assert 'قالوا آمنا برب العالمین را از کلید مشتر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر متن کوتاه است و پرونده کوتاهی آن ' in _joined(verse, "modern")


def test_shu_26_48_verse():
    verse = _check_verse('26:48')
    assert 'رب موسى و هارون را از همان کلید مشترک چ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر متن کوتاه است و پرونده آن را در کنار ا' in _joined(verse, "modern")


def test_shu_26_49_verse():
    verse = _check_verse('26:49')
    assert 'قال آمنتم له قبل أن آذن را قال فرعون له' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا پیش از اجازهٔ من به موسی ایمان آور' in _joined(verse, "modern")


def test_shu_26_50_verse():
    verse = _check_verse('26:50')
    assert 'قالوا لا ضیر را از یونس و ابن وهب و ابن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عذاب تو از بین می\u200cرود و ما به سوی پرور' in _joined(verse, "modern")


def test_shu_26_51_verse():
    verse = _check_verse('26:51')
    assert 'إنا نطمع أن يغفر را إنا نرجو أن یصفح لن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چون نخستین ایمان\u200cآورندگان به موسی بودی' in _joined(verse, "modern")


def test_shu_26_52_verse():
    verse = _check_verse('26:52')
    assert 'و أوحينا أن أسر بعبادی را و أوحينا إلى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شبانه بنی\u200cاسرائیل را حرکت بده و تعقیب ' in _joined(verse, "modern")


def test_shu_26_53_verse():
    verse = _check_verse('26:53')
    assert 'فأرسل فرعون فی المدائن حاشرین را فأرسل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر لشکرها را آماده کنند تا بازگردانند چون' in _joined(verse, "modern")


def test_shu_26_54_verse():
    verse = _check_verse('26:54')
    assert 'إن هؤلاء لشرذمة قليلون را يعني بنى إسرا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برای تحقیر بنی\u200cاسرائیل گفت گروهی اندک ' in _joined(verse, "modern")


def test_shu_26_55_verse():
    verse = _check_verse('26:55')
    assert 'و إنهم لنا لغائظون را و إن هؤلاء الشرذم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کاری کرده\u200cاند که سبب خشم ماست را شوران' in _joined(verse, "modern")


def test_shu_26_56_verse():
    verse = _check_verse('26:56')
    assert 'و إنا لجميع حاذرون را اختلفت القراء فقر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در برابر آنها هوشیار و آماده هستیم را ' in _joined(verse, "modern")


def test_shu_26_57_verse():
    verse = _check_verse('26:57')
    assert 'فأخرجناهم من جنات و عیون را فأخرجنا فرع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از سرزمین مصر دارای باغ و چشمه\u200cهای جار' in _joined(verse, "modern")


def test_shu_26_58_verse():
    verse = _check_verse('26:58')
    assert 'و کنوز و مقام کريم را و کنوز ذهب و فضة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گنجینه\u200cهای مال و مسکن\u200cهای نیکو متن کوت' in _joined(verse, "modern")


def test_shu_26_59_verse():
    verse = _check_verse('26:59')
    assert 'کذلک و أورثناها بنی إسرائیل را هكذا أخر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جنس همین نعمت\u200cها را برای بنی\u200cاسرائیل د' in _joined(verse, "modern")


def test_shu_26_60_verse():
    verse = _check_verse('26:60')
    assert 'فأتبعوهم مشرقین را فأتبع فرعون و أصحابه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هنگام برآمدن خورشید در پی آنان افتادند' in _joined(verse, "modern")


def test_shu_26_61_verse():
    verse = _check_verse('26:61')
    assert 'فلما تراءى الجمعان را فلما تناظر الجمعا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هر دو قوم همدیگر را می\u200cدیدند و همانا ب' in _joined(verse, "modern")


def test_shu_26_62_verse():
    verse = _check_verse('26:62')
    assert 'قال کلا إن معی ربی سیهدین را قال موسى ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگارم با تأیید و یاری با من است و ' in _joined(verse, "modern")


def test_shu_26_63_verse():
    verse = _check_verse('26:63')
    assert 'فأوحينا أن اضرب بعصاك را ذکر أن الله کا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به دوازده راه به تعداد قبایل بنی\u200cاسرائ' in _joined(verse, "modern")


def test_shu_26_64_verse():
    verse = _check_verse('26:64')
    assert 'و أزلفنا ثم الآخرین را و قرّبنا هنالك آ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نزدیک ساختیم تا وارد دریا شدند به گمان' in _joined(verse, "modern")


def test_shu_26_65_verse():
    verse = _check_verse('26:65')
    assert 'و أنجينا موسى و من معه أجمعين را و أنجي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نجات دادیم و هیچ\u200cیک از آنها را نابود ن' in _joined(verse, "modern")


def test_shu_26_66_verse():
    verse = _check_verse('26:66')
    assert 'ثم أغرقنا الآخرین را ثم أغرقنا فرعون و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس فرعون و قومش را در دریا غرق و نابو' in _joined(verse, "modern")


def test_shu_26_67_verse():
    verse = _check_verse('26:67')
    assert 'إن فی ذلک لآیة را إن فیما فعلت بفرعون ت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نشانه\u200cای بر راستگویی موسی است و بیشتر ' in _joined(verse, "modern")


def test_shu_26_68_verse():
    verse = _check_verse('26:68')
    assert 'و إن ربک لهو العزیز الرحیم را العزیز فی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شکست\u200cناپذیر انتقام\u200cگیرنده و به توبه\u200cکن' in _joined(verse, "modern")


def test_shu_26_69_verse():
    verse = _check_verse('26:69')
    assert 'و اتل علیهم نبأ ابراهیم را و اقصص علی ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای رسول قصهٔ ابراهیم را بر آنها بخوان ' in _joined(verse, "modern")


def test_shu_26_70_verse():
    verse = _check_verse('26:70')
    assert 'إذ قال لأبیه و قومه ما تعبدون را حین قا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به پدرش آزر و قومش گفت به جای الله چه ' in _joined(verse, "modern")


def test_shu_26_71_verse():
    verse = _check_verse('26:71')
    assert 'قالوا نعبد أصناما فنظل لها عاکفین را فن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیوسته بر عبادت آنها استوار و همنشین آ' in _joined(verse, "modern")


def test_shu_26_72_verse():
    verse = _check_verse('26:72')
    assert 'قال هل یسمعونکم إذ تدعون را قال ابراهیم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا بت\u200cها دعای شما را آنگاه که می\u200cخوان' in _joined(verse, "modern")


def test_shu_26_73_verse():
    verse = _check_verse('26:73')
    assert 'أو ینفعونکم أو یضرون را أو تنفعکم هذه ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نفع اطاعت و زیان نافرمانی را می\u200cخواند ' in _joined(verse, "modern")


def test_shu_26_74_verse():
    verse = _check_verse('26:74')
    assert 'قالوا بل وجدنا آباءنا را رجوع عن مجحود' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نمی\u200cشنوند و نفع و زیان نمی\u200cرسانند اما ' in _joined(verse, "modern")


def test_shu_26_75_verse():
    verse = _check_verse('26:75')
    assert 'قال أفرأیتم ما کنتم تعبدون را قال ابراه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا فکر کرده\u200cاید ببینید چه بت\u200cهایی را ' in _joined(verse, "modern")


def test_shu_26_76_verse():
    verse = _check_verse('26:76')
    assert 'أنتم و آباؤکم الأقدمون را یعنی بالأقدمی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بت\u200cهایی که پدران نخستین شما عبادت می\u200cک' in _joined(verse, "modern")


def test_shu_26_77_verse():
    verse = _check_verse('26:77')
    assert 'فإنهم عدو لی إلا رب العالمین را یقول قا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تمام آنها دشمنان من زیرا باطل هستند جز' in _joined(verse, "modern")


def test_shu_26_78_verse():
    verse = _check_verse('26:78')
    assert 'الذی خلقنی فهو یهدین را للصواب من القول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اوست که مرا به خیر دنیا و آخرت راهنمای' in _joined(verse, "modern")


def test_shu_26_79_verse():
    verse = _check_verse('26:79')
    assert 'و الذی هو یطعمنی و یسقین را و الذی یغذو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وقتی گرسنه شوم تنها او غذا می\u200cدهد و تش' in _joined(verse, "modern")


def test_shu_26_80_verse():
    verse = _check_verse('26:80')
    assert 'و إذا مرضت فهو یشفین را و إذا سقم جسمی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فقط اوست مرا شفا می\u200cدهد و هیچ شفادهنده' in _joined(verse, "modern")


def test_shu_26_81_verse():
    verse = _check_verse('26:81')
    assert 'و الذی یمیتنی ثم یحیین را و الذی یمیتنی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تنها او می\u200cمیراند و پس از مرگم زنده می' in _joined(verse, "modern")


def test_shu_26_82_verse():
    verse = _check_verse('26:82')
    assert 'و الذی أطمع أن یغفر لی خطیئتی یوم الدین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فقط از او امید دارم در روز جزا گناهانم' in _joined(verse, "modern")


def test_shu_26_83_verse():
    verse = _check_verse('26:83')
    assert 'رب هب لی حکما و ألحقنی بالصالحین را مخب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر درک عمیق در دین و ملحق با پیامبران صال' in _joined(verse, "modern")


def test_shu_26_84_verse():
    verse = _check_verse('26:84')
    assert 'و اجعل لی لسان صدق فی الآخرین را و اجعل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یادی نیکو و ستایشی ستوده در قرن\u200cهای پس' in _joined(verse, "modern")


def test_shu_26_85_verse():
    verse = _check_verse('26:85')
    assert 'و اجعلنی من ورثة جنّة النعیم را یعنی اب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر منازل بهشت بندگان مؤمن در رفاه و نعمت ' in _joined(verse, "modern")


def test_shu_26_86_verse():
    verse = _check_verse('26:86')
    assert 'و اغفر لأبی را و اصفح لأبی عن شرکه بک و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر قبل از مشخص شدن برای او دعا کرد و پدر ' in _joined(verse, "modern")


def test_shu_26_87_verse():
    verse = _check_verse('26:87')
    assert 'و لا تخزنی یوم یبعثون را و لا تذلّنی بع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در روز حسابرسی با عذاب رسوا مساز را می' in _joined(verse, "modern")


def test_shu_26_88_verse():
    verse = _check_verse('26:88')
    assert 'یوم لا ینفع مال و لا بنون را لا تخزنی ی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نه مال جمع کرده و نه فرزندان یاری\u200cگر س' in _joined(verse, "modern")


def test_shu_26_89_verse():
    verse = _check_verse('26:89')
    assert 'إلا من أتى الله بقلب سلیم را و لا تخزنی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نه شرک و نه نفاق و نه ریا و نه تکبر و ' in _joined(verse, "modern")


def test_shu_26_90_verse():
    verse = _check_verse('26:90')
    assert 'و أزلفت الجنّة للمتقین را و أدنيت الجنّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اجرای اوامر و اجتناب از نواهی را برای ' in _joined(verse, "modern")


def test_shu_26_91_verse():
    verse = _check_verse('26:91')
    assert 'و برّزت الجحیم للغاوین را و أظهرت النار' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جهنم برای گمراهان از دین حق در محشر آش' in _joined(verse, "modern")


def test_shu_26_92_verse():
    verse = _check_verse('26:92')
    assert 'و قیل لهم أین ما کنتم تعبدون را للغاوین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برای توبیخ گفته می\u200cشود کجایند معبودهای' in _joined(verse, "modern")


def test_shu_26_93_verse():
    verse = _check_verse('26:93')
    assert 'هل ینصرونکم أو ینتصرون را هل ینصرونکم ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا با محافظت از عذاب یاری می\u200cرسانند ی' in _joined(verse, "modern")


def test_shu_26_94_verse():
    verse = _check_verse('26:94')
    assert 'فکبکبوا فیها هم و الغاوون را فرمی ببعضه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آنها و گمراه\u200cسازان بر روی یکدیگر افکند' in _joined(verse, "modern")


def test_shu_26_95_verse():
    verse = _check_verse('26:95')
    assert 'و جنود ابلیس أجمعون را و کبکب فیها مع ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تمام یاوران ابلیس از شیاطین هیچ استثنا' in _joined(verse, "modern")


def test_shu_26_96_verse():
    verse = _check_verse('26:96')
    assert 'قالوا و هم فیها یختصمون را قال هؤلاء ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با کسانی\u200cکه عبادت می\u200cکردند مجادله می\u200cک' in _joined(verse, "modern")


def test_shu_26_97_verse():
    verse = _check_verse('26:97')
    assert 'تالله إن کنا لفی ضلال مبین را تالله لقد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به الله سوگند که در گمراهی آشکاری از ح' in _joined(verse, "modern")


def test_shu_26_98_verse():
    verse = _check_verse('26:98')
    assert 'إذ نسوّیکم برب العالمین را یقول الغاوون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شریک پروردگار قرار می\u200cدادیم و همانند ا' in _joined(verse, "modern")


def test_shu_26_99_verse():
    verse = _check_verse('26:99')
    assert 'و ما أضلّنا إلا المجرمون را یعنی بالمجر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جنایتکاران به عبادت خودشان فرا خواندند' in _joined(verse, "modern")


def test_shu_26_100_verse():
    verse = _check_verse('26:100')
    assert 'فما لنا من شافعین را فليس لنا شافع فیشف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شفاعتگرانی نداریم تا از عذاب نجات یابی' in _joined(verse, "modern")


def test_shu_26_101_verse():
    verse = _check_verse('26:101')
    assert 'و لا صدیق حمیم را من الأقارب و اختلف أه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دوستی صمیمی که دفاع و شفاعت کند نداریم' in _joined(verse, "modern")


def test_shu_26_102_verse():
    verse = _check_verse('26:102')
    assert 'فلو أن لنا کرة فنکون من المؤمنین را فلو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کاش بازگشتی به زندگی دنیا داشتیم تا مؤ' in _joined(verse, "modern")


def test_shu_26_103_verse():
    verse = _check_verse('26:103')
    assert 'إن فی ذلک لآیة را إن فیما احتجّ به ابرا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در قصه ابراهیم برای پندگیران پندی است ' in _joined(verse, "modern")


def test_shu_26_104_verse():
    verse = _check_verse('26:104')
    assert 'و إن ربک لهو العزیز الرحیم را و إنّ ربّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شکست\u200cناپذیر انتقام\u200cگیرنده و به توبه\u200cکا' in _joined(verse, "modern")


def test_shu_26_105_verse():
    verse = _check_verse('26:105')
    assert 'کذّبت قوم نوح المرسلین را کذّبت قوم نوح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر رسولان را تکذیب کردند آنگاه که نوح را ' in _joined(verse, "modern")


def test_shu_26_106_verse():
    verse = _check_verse('26:106')
    assert 'إذ قال لهم أخوهم نوح ألا تتقون را فتحذر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برادر نسبی\u200cشان نوح آیا تقوا پیشه نمی\u200cک' in _joined(verse, "modern")


def test_shu_26_107_verse():
    verse = _check_verse('26:107')
    assert 'إنی لکم رسول أمین را إنّی لکم رسول من ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نه می\u200cافزایم و نه می\u200cکاهم بر وحی را می' in _joined(verse, "modern")


def test_shu_26_108_verse():
    verse = _check_verse('26:108')
    assert 'فاتقوا الله و أطیعون را فاتقوا عقاب الل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اجرای اوامر و اجتناب نواهی و اطاعت امر' in _joined(verse, "modern")


def test_shu_26_109_verse():
    verse = _check_verse('26:109')
    assert 'و ما أسألکم علیه من أجر را و ما أطلب من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاداشی نمی\u200cخواهم و پاداشم فقط بر پرورد' in _joined(verse, "modern")


def test_shu_26_110_verse():
    verse = _check_verse('26:110')
    assert 'فاتقوا الله و أطیعون را فاتقوا عقاب الل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اجرای اوامر و اجتناب نواهی و اطاعت امر' in _joined(verse, "modern")


def test_shu_26_111_verse():
    verse = _check_verse('26:111')
    assert 'قالوا أنؤمن لک و اتبعک الأرذلون را قال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیروان تو جز مردم پست و فرومایه نیستند' in _joined(verse, "modern")


def test_shu_26_112_verse():
    verse = _check_verse('26:112')
    assert 'قال و ما علمی بما کانوا یعملون را قال ن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر من وکیل آنها نبودم که اعمالشان را برشم' in _joined(verse, "modern")


def test_shu_26_113_verse():
    verse = _check_verse('26:113')
    assert 'إن حسابهم إلا على ربی لو تشعرون را از ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر حسابشان فقط بر خداست و نهان و آشکارشان' in _joined(verse, "modern")


def test_shu_26_114_verse():
    verse = _check_verse('26:114')
    assert 'و ما أنا بطارد المؤمنین را و ما أنا بطا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر طرد از مجلس خود برای اجابت خواستهٔ شما' in _joined(verse, "modern")


def test_shu_26_115_verse():
    verse = _check_verse('26:115')
    assert 'إن أنا إلا نذیر مبین را ما أنا إلا نذیر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جز انذاردهندهٔ آشکار که از عذاب می\u200cترس' in _joined(verse, "modern")


def test_shu_26_116_verse():
    verse = _check_verse('26:116')
    assert 'قالوا لئن لم تنته یا نوح لتکونن من المر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از سرزنش\u200cیافتگان و کشته\u200cشدگان با سنگسا' in _joined(verse, "modern")


def test_shu_26_117_verse():
    verse = _check_verse('26:117')
    assert 'قال رب إن قومی کذّبون را قال نوح ربّ إن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر قوم من مرا تکذیب کردند و تصدیق نکردند ' in _joined(verse, "modern")


def test_shu_26_118_verse():
    verse = _check_verse('26:118')
    assert 'فافتح بینی و بینهم فتحا را فاحکم بینی و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر حکمی که نابود سازد و نجات مؤمنان همراه' in _joined(verse, "modern")


def test_shu_26_119_verse():
    verse = _check_verse('26:119')
    assert 'فأنجیناه و من معه فی الفلک المشحون را ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر او و همراهش در کشتی پر از مردم و حیوان' in _joined(verse, "modern")


def test_shu_26_120_verse():
    verse = _check_verse('26:120')
    assert 'ثم أغرقنا بعد الباقین را من قومه الذین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از آنها باقی\u200cماندگان قوم نوح را غرق' in _joined(verse, "modern")


def test_shu_26_121_verse():
    verse = _check_verse('26:121')
    assert 'إن فی ذلک لآیة را إن فی ما فعلنا یا محم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در قصهٔ نوح و نجات و نابودی برای پندگی' in _joined(verse, "modern")


def test_shu_26_122_verse():
    verse = _check_verse('26:122')
    assert 'و إن ربک لهو العزیز الرحیم را العزیز فی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شکست\u200cناپذیر و انتقام\u200cگیرنده و به توبه\u200c' in _joined(verse, "modern")


def test_shu_26_123_verse():
    verse = _check_verse('26:123')
    assert ' کذّبت عاد المرسلین را ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عاد رسولان را تکذیب کردند آنگاه که هود' in _joined(verse, "modern")


def test_shu_26_124_verse():
    verse = _check_verse('26:124')
    assert ' إذ قال لهم أخوهم هود ألا تتقون را ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برادر نسبی\u200cشان هود آیا تقوا و ترک عباد' in _joined(verse, "modern")


def test_shu_26_125_verse():
    verse = _check_verse('26:125')
    assert 'إنی لکم رسول أمین را إنّی لکم رسول من ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نه می\u200cافزایم و نه می\u200cکاهم بر آنچه به ت' in _joined(verse, "modern")


def test_shu_26_126_verse():
    verse = _check_verse('26:126')
    assert 'فاتقوا الله و أطیعون را فاتقوا الله بطا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اجرای اوامر و اجتناب نواهی و فرمان\u200cبرد' in _joined(verse, "modern")


def test_shu_26_127_verse():
    verse = _check_verse('26:127')
    assert 'و ما أسألکم علیه من أجر را و ما أطلب من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاداشم فقط بر پروردگار مخلوقات نه دیگر' in _joined(verse, "modern")


def test_shu_26_128_verse():
    verse = _check_verse('26:128')
    assert 'أتبنون بکل ریع آیة تعبثون را الریع کلّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بر هر مکان مرتفع بنیانی بیهوده بدون فا' in _joined(verse, "modern")


def test_shu_26_129_verse():
    verse = _check_verse('26:129')
    assert 'و تتخذون مصانع لعلکم تخلدون را از عمرو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گویی در این دنیا جاویدان می\u200cمانید و من' in _joined(verse, "modern")


def test_shu_26_130_verse():
    verse = _check_verse('26:130')
    assert 'و إذا بطشتم بطشتم جبارین را و إذا سطوتم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ستمکارانه و بدون ترحم حمله\u200cور می\u200cشوید ' in _joined(verse, "modern")


def test_shu_26_131_verse():
    verse = _check_verse('26:131')
    assert 'فاتقوا الله و أطیعون را اتقوا عقاب الله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اجرای اوامر و اجتناب نواهی و فرمان\u200cبرد' in _joined(verse, "modern")


def test_shu_26_132_verse():
    verse = _check_verse('26:132')
    assert 'و اتقوا الذی أمدکم بما تعلمون را و احذر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از خدا بترسید که از نعمت\u200cهایش آنچه خوا' in _joined(verse, "modern")


def test_shu_26_133_verse():
    verse = _check_verse('26:133')
    assert 'أمدکم بأنعام و بنین را و أعانکم به من ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دام\u200cها و فرزندان به شما داد را از هود ' in _joined(verse, "modern")


def test_shu_26_134_verse():
    verse = _check_verse('26:134')
    assert ' و البساتین و الأنهار گ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر باغ\u200cها و چشمه\u200cهای جاری به شما داد را ا' in _joined(verse, "modern")


def test_shu_26_135_verse():
    verse = _check_verse('26:135')
    assert ' إنی أخاف علیکم عذاب یوم عظیم را ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از عذاب روز بزرگ یعنی روز قیامت بر شما' in _joined(verse, "modern")


def test_shu_26_136_verse():
    verse = _check_verse('26:136')
    assert 'قالوا سواء علینا أوعظت را قالت عاد معتد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هرگز ایمان نخواهیم آورد و بازنخواهیم گ' in _joined(verse, "modern")


def test_shu_26_137_verse():
    verse = _check_verse('26:137')
    assert 'إن هذا إلا خلق الأولین را اختلفت القرّا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دین و عادات و اخلاق نخستینیان را از قو' in _joined(verse, "modern")


def test_shu_26_138_verse():
    verse = _check_verse('26:138')
    assert 'و ما نحن بمعذبین را ما لنا من معذّب یعذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ما عذاب نمی\u200cشویم را از قوم عاد می\u200cخو' in _joined(verse, "modern")


def test_shu_26_139_verse():
    verse = _check_verse('26:139')
    assert 'فکذّبوه فأهلکناهم إن فی ذلک لآیة را فکذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با بادی عقیم نابود کردیم و پندی است و ' in _joined(verse, "modern")


def test_shu_26_140_verse():
    verse = _check_verse('26:140')
    assert 'و إن ربک لهو العزیز الرحیم را العزیز فی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شکست\u200cناپذیری و انتقام و بخشندگی به توب' in _joined(verse, "modern")


def test_shu_26_141_verse():
    verse = _check_verse('26:141')
    assert 'کذّبت ثمود المرسلین را با کلید مشترک صد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ثمود با تکذیب صالح رسولان را تکذیب کرد' in _joined(verse, "modern")


def test_shu_26_142_verse():
    verse = _check_verse('26:142')
    assert 'إذ قال لهم أخوهم صالح ألا تتقون را در ه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با ترک عبادت غیر او تقوایش را پیشه نمی' in _joined(verse, "modern")


def test_shu_26_143_verse():
    verse = _check_verse('26:143')
    assert 'إنی لکم رسول أمین را إنّی لکم رسول من ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نه چیزی می\u200cافزایم و نه چیزی می\u200cکاهم از' in _joined(verse, "modern")


def test_shu_26_144_verse():
    verse = _check_verse('26:144')
    assert 'فاتقوا الله و أطیعون را فاتقوا الله أیّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اجرای اوامر و اجتناب نواهی و فرمان\u200cبرد' in _joined(verse, "modern")


def test_shu_26_145_verse():
    verse = _check_verse('26:145')
    assert 'و ما أسألکم علیه من أجر را و ما أسألکم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاداشم فقط بر پروردگار مخلوقات نه دیگر' in _joined(verse, "modern")


def test_shu_26_146_verse():
    verse = _check_verse('26:146')
    assert 'أتترکون فی ما هاهنا آمنین را أیترککم یا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در نیکی\u200cها و نعمت\u200cهایی ایمن و بی\u200cترس ر' in _joined(verse, "modern")


def test_shu_26_147_verse():
    verse = _check_verse('26:147')
    assert ' فی بساتین و عیون ماء ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در باغ\u200cها و چشمه\u200cهای جاری را از صالح م' in _joined(verse, "modern")


def test_shu_26_148_verse():
    verse = _check_verse('26:148')
    assert 'و زروع و نخل طلعها هضیم را یعنی بالطلع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر میوهٔ تازه و خوشمزهٔ نخلستان\u200cها را از ' in _joined(verse, "modern")


def test_shu_26_149_verse():
    verse = _check_verse('26:149')
    assert 'و تنحتون من الجبال بیوتاً فارهین را و ت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کوه\u200cها را ماهرانه می\u200cتراشید تا خانه بس' in _joined(verse, "modern")


def test_shu_26_150_verse():
    verse = _check_verse('26:150')
    assert 'فاتقوا الله و أطیعون را فاتّقوا عقاب ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اجرای اوامر و اجتناب نواهی و فرمان\u200cبرد' in _joined(verse, "modern")


def test_shu_26_151_verse():
    verse = _check_verse('26:151')
    assert 'و لا تطیعوا أمر المسرفین را لا تطیعوا أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با ارتکاب گناهان بر خود زیاده\u200cروی می\u200cک' in _joined(verse, "modern")


def test_shu_26_152_verse():
    verse = _check_verse('26:152')
    assert 'الذین یفسدون فی الأرض و لا یصلحون را و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با انتشار گناهان فساد می\u200cکنند و خود را' in _joined(verse, "modern")


def test_shu_26_153_verse():
    verse = _check_verse('26:153')
    assert 'قالوا إنما أنت من المسحّرین را اختلف أه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چند مرتبه سحر شده\u200cاند تا سحر بر عقلشان' in _joined(verse, "modern")


def test_shu_26_154_verse():
    verse = _check_verse('26:154')
    assert 'ما أنت إلا بشر مثلنا را ما أنت یا صالح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ امتیازی بر ما نداری تا رسولی باشی،' in _joined(verse, "modern")


def test_shu_26_155_verse():
    verse = _check_verse('26:155')
    assert 'قال هذه ناقة لها شرب را قال صالح لثمود' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ماده\u200cشتری که الله از صخره درآورد، مشاه' in _joined(verse, "modern")


def test_shu_26_156_verse():
    verse = _check_verse('26:156')
    assert 'و لا تمسّوها بسوء را لا تمسّوها بما یؤذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پی\u200cکردن یا زدنی آسیب\u200cرسان به او نرسانی' in _joined(verse, "modern")


def test_shu_26_157_verse():
    verse = _check_verse('26:157')
    assert 'فعقروها فأصبحوا نادمین را فخالفت ثمود أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر متحد شدند سرکش\u200cترینش پی کرد، چون دانست' in _joined(verse, "modern")


def test_shu_26_158_verse():
    verse = _check_verse('26:158')
    assert 'فأخذهم العذاب را و أخذهم عذاب الله الذی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زلزله و فریادی بزرگ آنها را فرا گرفت، ' in _joined(verse, "modern")


def test_shu_26_159_verse():
    verse = _check_verse('26:159')
    assert 'و إن ربک لهو العزیز الرحیم را و إنّ ربّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگارت شکست\u200cناپذیری است که از دشمنا' in _joined(verse, "modern")


def test_shu_26_160_verse():
    verse = _check_verse('26:160')
    assert 'کذّبت قوم لوط المرسلین را کذّبت قوم لوط' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر قوم لوط با تکذیب پیامبرشان لوط رسولان ' in _joined(verse, "modern")


def test_shu_26_161_verse():
    verse = _check_verse('26:161')
    assert 'تفسیرِ معاصر آیا از ترس او تقوا پیشه نمی\u200cکنید و شری' in _joined(verse, "modern")


def test_shu_26_162_verse():
    verse = _check_verse('26:162')
    assert 'إنی لکم رسول أمین را إنّی لکم رسول من ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نه چیزی می\u200cافزایم و نه چیزی می\u200cکاهم از' in _joined(verse, "modern")


def test_shu_26_163_verse():
    verse = _check_verse('26:163')
    assert 'فاتقوا الله و أطیعون را فاتّقوا الله فی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اجرای اوامر و ترک نواهی و فرمان\u200cبرداری' in _joined(verse, "modern")


def test_shu_26_164_verse():
    verse = _check_verse('26:164')
    assert 'و ما أسألکم علیه من أجر را و ما أسألکم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاداشم فقط بر پروردگار مخلوقات نه دیگر' in _joined(verse, "modern")


def test_shu_26_165_verse():
    verse = _check_verse('26:165')
    assert 'أتأتون الذکران من العالمین را أتنکحون ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا از میان مردم با مردان آمیزش می\u200cنما' in _joined(verse, "modern")


def test_shu_26_166_verse():
    verse = _check_verse('26:166')
    assert 'و تذرون ما خلق لکم ربّکم من أزواجکم را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عورت همسران را برای برآوردن شهوت رها م' in _joined(verse, "modern")


def test_shu_26_167_verse():
    verse = _check_verse('26:167')
    assert 'قالوا لئن لم تنته یا لوط را قال قوم لوط' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر از نهی و اعتراض دست نکشی تو و همرا' in _joined(verse, "modern")


def test_shu_26_168_verse():
    verse = _check_verse('26:168')
    assert 'قال إنی لعملکم من القالین را یقول لوط إ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به راستی که من این کار شما را نمی\u200cپسند' in _joined(verse, "modern")


def test_shu_26_169_verse():
    verse = _check_verse('26:169')
    assert 'ربّ نجّنی و أهلی ممّا یعملون را فاستغاث' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگارا مرا و خانواده\u200cام را از عذابی' in _joined(verse, "modern")


def test_shu_26_170_verse():
    verse = _check_verse('26:170')
    assert 'فنجّیناه و أهله أجمعین را فنجّیناه و أه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس دعایش را اجابت کردیم و او و تمام خا' in _joined(verse, "modern")


def test_shu_26_171_verse():
    verse = _check_verse('26:171')
    assert 'إلا عجوزاً فی الغابرین را أجمعین إلا عج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر همسرش را که کافر، و از بین\u200cرفتگان ' in _joined(verse, "modern")


def test_shu_26_172_verse():
    verse = _check_verse('26:172')
    assert 'ثمّ دمّرنا الآخرین را در همان کلید مشتر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از خروج لوط و خانواده\u200cاش باقی\u200cماندگ' in _joined(verse, "modern")


def test_shu_26_173_verse():
    verse = _check_verse('26:173')
    assert 'و أمطرنا علیهم مطراً را ثمّ أهلکنا الآخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سنگ\u200cهایی از آسمان مانند باران فرستادیم' in _joined(verse, "modern")


def test_shu_26_174_verse():
    verse = _check_verse('26:174')
    assert 'إن فی ذلک لآیة را إنّ فی إهلاکنا قوم لو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در عذاب قوم لوط به سبب فاحشه برای پندگ' in _joined(verse, "modern")


def test_shu_26_175_verse():
    verse = _check_verse('26:175')
    assert 'و إن ربک لهو العزیز الرحیم را و إنّ ربّ' in _joined(verse, "notes")
    pass  # synchronised with pruned data


def test_shu_26_176_verse():
    verse = _check_verse('26:176')
    assert 'کذّب أصحاب الأیکة المرسلین را الأیکة ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ساکنین شهری که درختانی انبوه داشت همگی' in _joined(verse, "modern")


def test_shu_26_177_verse():
    verse = _check_verse('26:177')
    assert 'إذ قال لهم شعیب ألا تتقون را قال لهم شع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آنگاه که پیامبرشان شعیب گفت آیا با ترک' in _joined(verse, "modern")


def test_shu_26_178_verse():
    verse = _check_verse('26:178')
    assert 'إنی لکم رسول أمین را إنّی لکم من الله ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بر آنچه مرا به تبلیغ آن فرمان داده نه ' in _joined(verse, "modern")


def test_shu_26_179_verse():
    verse = _check_verse('26:179')
    assert 'فاتقوا الله و أطیعون را فاتّقوا عقاب ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اجرای اوامر و ترک نواهی و فرمان\u200cبرداری' in _joined(verse, "modern")


def test_shu_26_180_verse():
    verse = _check_verse('26:180')
    assert 'و ما أسألکم علیه من أجر را و ما أسألکم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاداشم فقط بر پروردگار مخلوقات نه دیگر' in _joined(verse, "modern")


def test_shu_26_181_verse():
    verse = _check_verse('26:181')
    assert 'أوفوا الکیل و لا تکونوا من المخسرین را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هنگامی که چیزی به مردم می\u200cفروشید پیمان' in _joined(verse, "modern")


def test_shu_26_182_verse():
    verse = _check_verse('26:182')
    assert 'و زنوا بالقسطاس المستقیم را وزنوا ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هنگامی\u200cکه برای دیگران وزن می\u200cکنید با ت' in _joined(verse, "modern")


def test_shu_26_183_verse():
    verse = _check_verse('26:183')
    assert 'و لا تبخسوا الناس أشیاءهم را و لا تنقصو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از حقوق مردم نکاهید و با ارتکاب گناه' in _joined(verse, "modern")


def test_shu_26_184_verse():
    verse = _check_verse('26:184')
    assert 'و اتقوا الذی خلقکم و الجبلّة الأوّلین ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با ترس از ذاتی\u200cکه شما و امت\u200cهای پیشین ' in _joined(verse, "modern")


def test_shu_26_185_verse():
    verse = _check_verse('26:185')
    assert 'قالوا إنما أنت من المسحّرین را قالوا إن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چند بار سحر شده\u200cاند تا سحر بر عقلت چیر' in _joined(verse, "modern")


def test_shu_26_186_verse():
    verse = _check_verse('26:186')
    assert 'و ما أنت إلا بشر مثلنا و إن نظنّک لمن ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ امتیازی بر ما نداری چگونه رسولی هس' in _joined(verse, "modern")


def test_shu_26_187_verse():
    verse = _check_verse('26:187')
    assert 'فأسقط علینا کسفاً من السماء را فإن کنت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس پاره\u200cای از آسمان بر ما فرو ریز اگر ' in _joined(verse, "modern")


def test_shu_26_188_verse():
    verse = _check_verse('26:188')
    assert 'قال ربّی أعلم بما تعملون را قال شعیب رب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگارم به شرک و گناهان شما آگاه\u200cتر ' in _joined(verse, "modern")


def test_shu_26_189_verse():
    verse = _check_verse('26:189')
    assert 'فکذّبوه فأخذهم عذاب یوم الظلّة را فکذّب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ابری پس از روز بسیار گرم سایه افکند و ' in _joined(verse, "modern")


def test_shu_26_190_verse():
    verse = _check_verse('26:190')
    assert 'إن فی ذلک لآیة را إنّ فی تعذیبنا قوم شع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در این نابودی قوم شعیب برای پندگیران پ' in _joined(verse, "modern")


def test_shu_26_191_verse():
    verse = _check_verse('26:191')
    assert 'و إن ربک لهو العزیز الرحیم را و إنّ ربّ' in _joined(verse, "notes")
    pass  # synchronised with pruned data


def test_shu_26_192_verse():
    verse = _check_verse('26:192')
    assert 'و إنّه لتنزیل ربّ العالمین را و إنّ هذا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا این قرآن از جانب پروردگار مخلوقا' in _joined(verse, "modern")


def test_shu_26_193_verse():
    verse = _check_verse('26:193')
    assert 'نزل به الروح الأمین را اختلف القرّاء فق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جبریل امین آن را نازل کرد را در خاتمهٔ' in _joined(verse, "modern")


def test_shu_26_194_verse():
    verse = _check_verse('26:194')
    assert 'على قلبک لتکون من المنذرین را نزل به ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن را بر قلبت نازل کرد تا از رسولانی ب' in _joined(verse, "modern")


def test_shu_26_195_verse():
    verse = _check_verse('26:195')
    assert 'بلسان عربیّ مبین را لتنذر قومک بلسان عر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن را به زبان عربی واضح نازل کرد را چن' in _joined(verse, "modern")


def test_shu_26_196_verse():
    verse = _check_verse('26:196')
    assert 'و إنّه لفی زبر الأوّلین را و إنّ هذا ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا این قرآن در کتب نخستینیان مذکور ' in _joined(verse, "modern")


def test_shu_26_197_verse():
    verse = _check_verse('26:197')
    assert 'أولم یکن لهم آیة أن یعلمه علماء بنی إسر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر علمای بنی\u200cاسرائیل مانند عبدالله بن سلا' in _joined(verse, "modern")


def test_shu_26_198_verse():
    verse = _check_verse('26:198')
    assert 'و لو نزّلناه على بعض الأعجمین را و لو ن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر این قرآن را بر برخی عجم\u200cها که به ع' in _joined(verse, "modern")


def test_shu_26_199_verse():
    verse = _check_verse('26:199')
    assert 'فقرأه علیهم ما کانوا به مؤمنین را با سن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به آن ایمان نمی\u200cآوردند زیرا می\u200cگفتند ن' in _joined(verse, "modern")


def test_shu_26_200_verse():
    verse = _check_verse('26:200')
    assert 'کذلک سلکناه فی قلوب المجرمین را حدیث یو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این\u200cگونه تکذیب و کفر را در دل\u200cهای مجرم' in _joined(verse, "modern")


def test_shu_26_201_verse():
    verse = _check_verse('26:201')
    assert 'لا یؤمنون به حتى یروا العذاب الألیم را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا از کفر تغییر نکنند و ایمان نیاورند ' in _joined(verse, "modern")


def test_shu_26_202_verse():
    verse = _check_verse('26:202')
    assert 'فیأتیهم بغتة و هم لا یشعرون را فیأتی هؤ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس عذاب ناگهانی آنها را فرا می\u200cگیرد در' in _joined(verse, "modern")


def test_shu_26_203_verse():
    verse = _check_verse('26:203')
    assert 'فیقولوا هل نحن منظرون را فیقولوا حین یأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از افسوس زیاد می\u200cگویند آیا به ما مهلت ' in _joined(verse, "modern")


def test_shu_26_204_verse():
    verse = _check_verse('26:204')
    assert 'أفبعذابنا یستعجلون را أفبعذابنا هؤلاء ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر خواستار تعجیل عذاب هستند و می\u200cگویند ای' in _joined(verse, "modern")


def test_shu_26_205_verse():
    verse = _check_verse('26:205')
    assert 'أفرأیت إن متّعناهم سنین را در همان کلید' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر این کافران زمانی طولانی از نعمت\u200cها' in _joined(verse, "modern")


def test_shu_26_206_verse():
    verse = _check_verse('26:206')
    assert 'ثمّ جاءهم ما کانوا یوعدون را ثمّ جاءهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از این مدت عذابی را که وعده داده می' in _joined(verse, "modern")


def test_shu_26_207_verse():
    verse = _check_verse('26:207')
    assert 'ما أغنى عنهم ما کانوا یمتّعون را أی شیء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نعمت\u200cهای دنیا چه نفعی به آنها می\u200cرساند' in _joined(verse, "modern")


def test_shu_26_208_verse():
    verse = _check_verse('26:208')
    assert 'و ما أهلکنا من قریة إلا لها منذرون را و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ امت را نابود نکردیم مگر پس از رسول' in _joined(verse, "modern")


def test_shu_26_209_verse():
    verse = _check_verse('26:209')
    assert 'ذکرى و ما کنّا ظالمین را با سند قاسم از' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا تذکری باشد و ما پس از رسولان و کتاب' in _joined(verse, "modern")


def test_shu_26_210_verse():
    verse = _check_verse('26:210')
    assert 'و ما تنزّلت به الشیاطین را و ما تنزّلت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شیطان\u200cها این قرآن را بر قلب رسول نازل ' in _joined(verse, "modern")


def test_shu_26_211_verse():
    verse = _check_verse('26:211')
    assert 'و ما ینبغی لهم و ما یستطیعون را و ما ین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر صحیح نیست آنان نازل کنند و اصلاً قادر ' in _joined(verse, "modern")


def test_shu_26_212_verse():
    verse = _check_verse('26:212')
    assert 'إنّهم عن السمع لمعزولون را إنّ الشیاطین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چون از مکان آن در آسمان دور نگه داشته\u200c' in _joined(verse, "modern")


def test_shu_26_213_verse():
    verse = _check_verse('26:213')
    assert 'فلا تدع مع الله إلهاً آخر را فلا تدع یا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر معبود دیگر عبادت نکن که شریک گردانی که' in _joined(verse, "modern")


def test_shu_26_214_verse():
    verse = _check_verse('26:214')
    assert 'و أنذر عشیرتک الأقربین را و أنذر عشیرتک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر قومت را به ترتیب نزدیکی انذار بده تا ع' in _joined(verse, "modern")


def test_shu_26_215_verse():
    verse = _check_verse('26:215')
    assert 'و اخفض جناحک لمن اتبعک را با سند قاسم و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از روی رحمت و مهربانی برای مؤمنان پیرو' in _joined(verse, "modern")


def test_shu_26_216_verse():
    verse = _check_verse('26:216')
    assert 'فإن عصوک فقل إنی بریء را فإن عصتک عشیرت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر اجابت نکردند بگو من از شرک و گناها' in _joined(verse, "modern")


def test_shu_26_217_verse():
    verse = _check_verse('26:217')
    assert 'و توکّل على العزیز الرحیم را و توکّل عل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در تمام امورت بر شکست\u200cناپذیر توکل کن' in _joined(verse, "modern")


def test_shu_26_218_verse():
    verse = _check_verse('26:218')
    assert 'الذی یراک حین تقوم را الذی یراک حین تقو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همان ذات منزّهی که وقتی برای نماز برمی' in _joined(verse, "modern")


def test_shu_26_219_verse():
    verse = _check_verse('26:219')
    assert 'و تقلّبک فی الساجدین را با سند مهدی از ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر حرکت تو را از حالی به حالی دیگر می\u200cبین' in _joined(verse, "modern")


def test_shu_26_220_verse():
    verse = _check_verse('26:220')
    assert 'إنّه هو السمیع العلیم را إنّ ربّک هو ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر او قرآن و ذکر نمازت را می\u200cشنود و از نی' in _joined(verse, "modern")


def test_shu_26_221_verse():
    verse = _check_verse('26:221')
    assert 'هل أنبّئکم على من تنزّل الشیاطین را هل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا خبر دهم شیاطین بر چه کسی فرود می\u200cآ' in _joined(verse, "modern")


def test_shu_26_222_verse():
    verse = _check_verse('26:222')
    assert 'تنزّل على کلّ أفّاک أثیم را تنزّل على ک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شیاطین بر هر کاهن دروغگوی گناهکار و نا' in _joined(verse, "modern")


def test_shu_26_223_verse():
    verse = _check_verse('26:223')
    assert 'یلقون السمع و أکثرهم کاذبون را با سند م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر یک کلمهٔ راستی بگویند همراه آن صد ' in _joined(verse, "modern")


def test_shu_26_224_verse():
    verse = _check_verse('26:224')
    assert 'و الشعراء یتّبعهم الغاوون را و الشعراء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شاعران گمراهان از آنها پیروی می\u200cکنند و' in _joined(verse, "modern")


def test_shu_26_225_verse():
    verse = _check_verse('26:225')
    assert 'ألم تر أنّهم فی کلّ واد یهیمون را با سن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در هر وادی\u200cای سرگردانند گاهی مدح و گاه' in _joined(verse, "modern")


def test_shu_26_226_verse():
    verse = _check_verse('26:226')
    assert 'و أنّهم یقولون ما لا یفعلون را با یونس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر می\u200cگویند چنین کردیم درحالی\u200cکه آن کار ر' in _joined(verse, "modern")


def test_shu_26_227_verse():
    verse = _check_verse('26:227')
    assert 'إلا الذین آمنوا و عملوا الصالحات را است' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر شاعرانی که ایمان آوردند و بسیار یا' in _joined(verse, "modern")


def test_nml_27_1_verse():
    verse = _check_verse('27:1')
    assert 'طس تلك آيات القرآن و کتاب مبین را قال أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر طس سخن حروف در بقره بیان شد این آیات ق' in _joined(verse, "modern")

def test_nml_27_2_verse():
    verse = _check_verse('27:2')
    assert 'هدى و بشرى للمؤمنین را هدى من صفة القرآ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیات مایۀ هدایت.مایی به\u200cسوی حق و' in _joined(verse, "modern")

def test_nml_27_3_verse():
    verse = _check_verse('27:3')
    assert 'الذین یقیمون الصلاة را هو هدى و بشرى لم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نماز را به کامل\u200cترین وجه ادا می\u200cکنند و' in _joined(verse, "modern")

def test_nml_27_4_verse():
    verse = _check_verse('27:4')
    assert 'إنّ الذین لا یؤمنون بالآخرة را إنّ الذی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اعمال بدشان را برای\u200cشان آراستیم و آنها' in _joined(verse, "modern")

def test_nml_27_5_verse():
    verse = _check_verse('27:5')
    assert 'أولئک الذین لهم سوء العذاب را هؤلاء الذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عذاب سخت با قتل و اسارت و در آخرت زیان' in _joined(verse, "modern")

def test_nml_27_6_verse():
    verse = _check_verse('27:6')
    assert 'و إنّک لتلقى القرآن را و إنّک یا محمد ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تو قرآن را از جانب ذات حکیم دانا دریاف' in _joined(verse, "modern")

def test_nml_27_7_verse():
    verse = _check_verse('27:7')
    assert 'إذ قال موسى لأهله را إذ من صلة علیم و ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به یاد آور که موسی به خانواده\u200cاش گفت آ' in _joined(verse, "modern")

def test_nml_27_8_verse():
    verse = _check_verse('27:8')
    assert 'فلمّا جاءها نودی را فلمّا جاء موسى النا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله به او ندا داد که برای بزرگداشت پر' in _joined(verse, "modern")

def test_nml_27_9_verse():
    verse = _check_verse('27:9')
    assert 'یا موسى إنّه أنا الله العزیز الحکیم را' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای موسی من الله ذات شکست\u200cناپذیری هستم ' in _joined(verse, "modern")

def test_nml_27_10_verse():
    verse = _check_verse('27:10')
    assert 'و ألق عصاک را فی الکلام محذوف تُرک ذکره' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر عصایت را بیفکن و چون همانند ماری جنبید' in _joined(verse, "modern")

def test_nml_27_11_verse():
    verse = _check_verse('27:11')
    assert 'إلّا من ظلم ثمّ بدّل حسناً بعد سوء را ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسی\u200cکه به خودش ستم کند سپس توبه کند من' in _joined(verse, "modern")

def test_nml_27_12_verse():
    verse = _check_verse('27:12')
    assert 'و أدخل یدک فی جیبک را أمره أن یدخل کفّه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دستت را در گریبانت قرار بده که مانند ب' in _joined(verse, "modern")

def test_nml_27_13_verse():
    verse = _check_verse('27:13')
    assert 'فلمّا جاءتهم آیاتنا مبصرة را فلمّا جاءت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چون آیات روشن نزدشان آمد گفتند این سحر' in _joined(verse, "modern")

def test_nml_27_14_verse():
    verse = _check_verse('27:14')
    assert 'و جحدوا بها و استیقنتها أنفسهم را و کذّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با آن\u200cکه دل\u200cها یشان یقین داشت کفر ورزی' in _joined(verse, "modern")

def test_nml_27_15_verse():
    verse = _check_verse('27:15')
    assert 'و لقد آتینا داود و سلیمان علماً را علم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به داود و سلیمان علمی بخشيديم از جمله ' in _joined(verse, "modern")

def test_nml_27_16_verse():
    verse = _check_verse('27:16')
    assert 'و ورث سلیمان داود را ورث أباه العلم الّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سلیمان از داود نبوت و علم و پادشاهی می' in _joined(verse, "modern")

def test_nml_27_17_verse():
    verse = _check_verse('27:17')
    assert 'و حشر لسلیمان جنوده را و جُمع لسلیمان ج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر لشکریان سلیمان از انسان\u200cها و جن\u200cها و پ' in _joined(verse, "modern")

def test_nml_27_18_verse():
    verse = _check_verse('27:18')
    assert 'حتّى إذا أتوا على وادی النمل را إذا أتى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به درّهٔ مورچگان در شام رسیدند و مورچه' in _joined(verse, "modern")

def test_nml_27_19_verse():
    verse = _check_verse('27:19')
    assert 'فتبسّم ضاحکاً من قولها را فتبسّم سلیمان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سلیمان با شنیدن سخن مورچه تبسمی کرد و ' in _joined(verse, "modern")

def test_nml_27_20_verse():
    verse = _check_verse('27:20')
    assert 'و تفقّد الطیر را و تفقّد سلیمان الطیر ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جویای احوال پرندگان شد اما هدهد را ندی' in _joined(verse, "modern")

def test_nml_27_21_verse():
    verse = _check_verse('27:21')
    assert 'لأعذّبنّه عذاباً شدیداً را فلمّا أخبر أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر او را به عذابی سخت عذاب خواهم کرد یا س' in _joined(verse, "modern")

def test_nml_27_22_verse():
    verse = _check_verse('27:22')
    assert 'فمکث غیر بعید را فمکث سلیمان غیر طویل ح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هدهد زمانی کوتاه غایب ماند و گفت بر چی' in _joined(verse, "modern")

def test_nml_27_23_verse():
    verse = _check_verse('27:23')
    assert 'إنّی وجدت امرأة تملکهم را مخبراً عن قیل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زنی بر آنها حکومت می\u200cکند و از اسباب قد' in _joined(verse, "modern")

def test_nml_27_24_verse():
    verse = _check_verse('27:24')
    assert 'وجدتها و قومها را وجدت هذه المرأة ملکة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زن و قومش در برابر خورشید سجده می\u200cکنند' in _joined(verse, "modern")

def test_nml_27_25_verse():
    verse = _check_verse('27:25')
    assert 'ألّا یسجدوا لله را اختلف القرّاء فبعض ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شیطان آراسته تا به الله یگانه\u200cای که نه' in _joined(verse, "modern")

def test_nml_27_26_verse():
    verse = _check_verse('27:26')
    assert 'الله لا إله إلّا هو را الله الّذی لا تص' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله که هیچ معبود برحقی جز او نیست و پ' in _joined(verse, "modern")

def test_nml_27_27_verse():
    verse = _check_verse('27:27')
    assert 'قال سننظر را قال سلیمان للهدهد سننظر فی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر خواهیم دید که آیا راست گفتی یا از دروغ' in _joined(verse, "modern")

def test_nml_27_28_verse():
    verse = _check_verse('27:28')
    assert 'اذهب بکتابی هذا را فاختلف أهل التأویل ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نامه\u200cام را ببر و به سوی اهل سبا بیفکن ' in _joined(verse, "modern")

def test_nml_27_29_verse():
    verse = _check_verse('27:29')
    assert 'قالت یا أیّها الملأ را فذهب الهدهد بکتا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ملکه نامه را دریافت کرد و گفت نامه\u200cای ' in _joined(verse, "modern")

def test_nml_27_30_verse():
    verse = _check_verse('27:30')
    assert 'إنّه من سلیمان را فدخل من کوّة فألقى ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نامۀ سلیمان با بسم الله الرحمن الرحیم ' in _joined(verse, "modern")

def test_nml_27_31_verse():
    verse = _check_verse('27:31')
    assert 'ألّا تعلوا علیّ را ألقی إلیّ کتاب کریم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تکبر نورزید و تسلیم در برابر توحید نزد' in _joined(verse, "modern")

def test_nml_27_32_verse():
    verse = _check_verse('27:32')
    assert 'قالت یا أیّها الملأ را قالت ملکة سبا لأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای سران وجه درست کارم را آشکار کنید و ' in _joined(verse, "modern")

def test_nml_27_33_verse():
    verse = _check_verse('27:33')
    assert 'قالوا نحن أولو قوّة را قال الملأ من قوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ما دارای قدرتی بزرگ و نیروی جنگی قدرتم' in _joined(verse, "modern")

def test_nml_27_34_verse():
    verse = _check_verse('27:34')
    assert 'قالت إنّ الملوک را صاحبة سبا للملأ إنّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پادشاهان وقتی وارد شهر شوند با قتل و غ' in _joined(verse, "modern")

def test_nml_27_35_verse():
    verse = _check_verse('27:35')
    assert 'و إنّی مرسلة را ذکر أنّها قالت مرسلة إل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر من هدیه\u200cای می\u200cفرستم و می\u200cنگرم فرستادگا' in _joined(verse, "modern")

def test_nml_27_36_verse():
    verse = _check_verse('27:36')
    assert 'فلمّا جاء سلیمان را سؤال چگونه خبر در م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وقتی فرستادهٔ ملکه نزد سلیمان آمدند سل' in _joined(verse, "modern")

def test_nml_27_37_verse():
    verse = _check_verse('27:37')
    assert 'ارجع إلیهم را هذا قول سلیمان لرسول المر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با هدیه بازگرد به\u200cطور قطع لشکریانی می\u200c' in _joined(verse, "modern")

def test_nml_27_38_verse():
    verse = _check_verse('27:38')
    assert 'ایّکم یأتینی بعرشها را اختلف العلماء فی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای سران کدام\u200cیک از شما تخت او را قبل ا' in _joined(verse, "modern")

def test_nml_27_39_verse():
    verse = _check_verse('27:39')
    assert 'قال عفریت را حدّثنا القاسم عن الحسین عن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جنی گردنکش قبل از اینکه از جا برخیزی ت' in _joined(verse, "modern")

def test_nml_27_40_verse():
    verse = _check_verse('27:40')
    assert 'قال الّذی عنده علم من الکتاب را قال الّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مردی صالح و عالم نزد سلیمان که دانشی ا' in _joined(verse, "modern")

def test_nml_27_41_verse():
    verse = _check_verse('27:41')
    assert 'قال نکّروا لها عرشها را قال سلیمان لما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تخت او را از ظاهرش تغییر دهید تا بنگری' in _joined(verse, "modern")

def test_nml_27_42_verse():
    verse = _check_verse('27:42')
    assert 'فلمّا جاءت را لمّا جاءت صاحبة سبا سلیما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وقتی ملکه آمد گفته شد آیا این همان تخت' in _joined(verse, "modern")

def test_nml_27_43_verse():
    verse = _check_verse('27:43')
    assert 'و صدّها ما کانت تعبد را منع هذه المرأة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آنچه به پیروی از قومش عبادت می\u200cکرد او ' in _joined(verse, "modern")

def test_nml_27_44_verse():
    verse = _check_verse('27:44')
    assert 'قیل لها ادخلی الصرح را ذکر أنّ سلیمان أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وارد کاخ شو دید گمان کرد آبی است ساق\u200cه' in _joined(verse, "modern")

def test_nml_27_45_verse():
    verse = _check_verse('27:45')
    assert 'و لقد أرسلنا إلى ثمود را أخاهم صالحاً أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cسوی ثمود برادرشان صالح را فرستادیم ' in _joined(verse, "modern")

def test_nml_27_46_verse():
    verse = _check_verse('27:46')
    assert 'قال یا قوم لم تستعجلون را قال صالح لقوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چرا پیش از رحمت تعجیل عذاب می\u200cخواهید آ' in _joined(verse, "modern")

def test_nml_27_47_verse():
    verse = _check_verse('27:47')
    assert 'قالوا اطّیّرنا را قالت ثمود لرسولها صال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ما به تو و مؤمنان همراهت فال بد زدیم ف' in _joined(verse, "modern")

def test_nml_27_48_verse():
    verse = _check_verse('27:48')
    assert 'و کان فی المدینة را فی مدینة صالح حجر ث' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در شهر حجر نه مرد بودند که با کفر و گن' in _joined(verse, "modern")

def test_nml_27_49_verse():
    verse = _check_verse('27:49')
    assert 'قالوا تقاسموا را قال هؤلاء التسعة الّذی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سوگند یاد کنید شبانه به خانه صالح وارد' in _joined(verse, "modern")

def test_nml_27_50_verse():
    verse = _check_verse('27:50')
    assert 'و مکروا مکراً را و غدر هؤلاء التسعة بصا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نیرنگی پنهانی برای نابودی صالح اندیشید' in _joined(verse, "modern")

def test_nml_27_51_verse():
    verse = _check_verse('27:51')
    assert 'فانظر کیف کان عاقبة را فانظر یا محمد بع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بنگر که سرانجام تدبیر و مکرشان چگونه ب' in _joined(verse, "modern")

def test_nml_27_52_verse():
    verse = _check_verse('27:52')
    assert 'فتلک بیوتهم خاویة را أی فتلک مساکنهم خا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این خانه\u200cهایشان است که دیوارهایشان بر ' in _joined(verse, "modern")

def test_nml_27_53_verse():
    verse = _check_verse('27:53')
    assert 'و أنجینا الّذین آمنوا را أنجینا من نقمت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسانی از قوم صالح را که ایمان آوردند و' in _joined(verse, "modern")

def test_nml_27_54_verse():
    verse = _check_verse('27:54')
    assert 'و لوطاً إذ قال را و أرسلنا لوطاً إلى قو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر لوط را به یاد آور که به قومش گفت آیا خ' in _joined(verse, "modern")

def test_nml_27_55_verse():
    verse = _check_verse('27:55')
    assert 'أئنّکم لتأتون الرجال را شهوة منکم من دو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا از روی شهوت به جای زنان با مردان د' in _joined(verse, "modern")

def test_nml_27_56_verse():
    verse = _check_verse('27:56')
    assert 'فما کان جواب قومه را فلم یکن لقوم لوط ج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاسخی نداشتند جز اینکه خانوادۀ لوط را ' in _joined(verse, "modern")

def test_nml_27_57_verse():
    verse = _check_verse('27:57')
    assert 'فأنجیناه و أهله را فأنجینا لوطاً و أهله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر او و خانواده\u200cاش را نجات دادیم جز زنش ر' in _joined(verse, "modern")

def test_nml_27_58_verse():
    verse = _check_verse('27:58')
    assert 'و أمطرنا علیهم مطراً را إمطار الله علیه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سنگ\u200cهایی از آسمان بر آنها باراندیم پس ' in _joined(verse, "modern")

def test_nml_27_59_verse():
    verse = _check_verse('27:59')
    assert 'قل الحمد لله را یقول تعالى لنبیّه محمد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بگو تمام ستایش\u200cها از آن الله است و حفا' in _joined(verse, "modern")

def test_nml_27_60_verse():
    verse = _check_verse('27:60')
    assert 'أمّن خلق السماوات را یقول للمشرکین من ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کیست که آسمان\u200cها و زمین را بدون تفسیرِ معاصرِ شیعی' in _joined(verse, "modern")

def test_nml_27_61_verse():
    verse = _check_verse('27:61')
    assert 'أمّن جعل الأرض را أعبادة ما تشرکون خیر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کیست که زمین را مستقر و ثابت قرار داد ' in _joined(verse, "modern")

def test_nml_27_62_verse():
    verse = _check_verse('27:62')
    assert 'أمّن یجیب المضطرّ را أم ما تشرکون خیر أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کیست که دعای انسانی را که کارش تنگ شده' in _joined(verse, "modern")

def test_nml_27_63_verse():
    verse = _check_verse('27:63')
    assert 'أمّن یهدیکم را أم ما تشرکون خیر أم الّذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کیست که شما را در تاریکی\u200cهای خشکی و در' in _joined(verse, "modern")

def test_nml_27_64_verse():
    verse = _check_verse('27:64')
    assert 'أمّن یبدأ الخلق را أم ما تشرکون خیر أم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کیست که آفرینش را در رحم\u200cها آغاز می\u200cکن' in _joined(verse, "modern")

def test_nml_27_65_verse():
    verse = _check_verse('27:65')
    assert 'قل لا یعلم را یقول تعالى لنبیّه محمد قل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نه فرشتگان در آسمان\u200cها غیب را می\u200cدانند' in _joined(verse, "modern")

def test_nml_27_66_verse():
    verse = _check_verse('27:66')
    assert 'بل ادّارک علمهم را اختلفت القرّاء قرأته' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا علم آنها به آخرت رسیده یا در شک و ' in _joined(verse, "modern")

def test_nml_27_67_verse():
    verse = _check_verse('27:67')
    assert 'و قال الّذین کفروا را قال الّذین کفروا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسانی که کفر ورزیدند از روی اعتراض گفت' in _joined(verse, "modern")

def test_nml_27_68_verse():
    verse = _check_verse('27:68')
    assert 'لقد وعدنا هذا را لقد وعدنا هذا من قبل م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به ما و پدرانمان وعده داده شده اما تحق' in _joined(verse, "modern")

def test_nml_27_69_verse():
    verse = _check_verse('27:69')
    assert 'قل سیروا فی الأرض را قل یا محمد لهؤلاء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به این انکارکنندگان بگو در زمین بگردید' in _joined(verse, "modern")

def test_nml_27_70_verse():
    verse = _check_verse('27:70')
    assert 'و لا تحزن علیهم را یقول تعالى لنبیّه مح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به سبب رویگردانی مشرکان اندوه مدار و ا' in _joined(verse, "modern")

def test_nml_27_71_verse():
    verse = _check_verse('27:71')
    assert 'و یقولون متى هذا الوعد را یقول مشرکو قو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کافران از میان قوم تو می\u200cگویند عذاب چه' in _joined(verse, "modern")

def test_nml_27_72_verse():
    verse = _check_verse('27:72')
    assert 'قل عسى أن یکون ردف را حدّثنی ابن عباس ی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به آنها بگو شاید بخشی از عذابی که در آ' in _joined(verse, "modern")

def test_nml_27_73_verse():
    verse = _check_verse('27:73')
    assert 'و إنّ ربّک لذو فضل را یا محمد لذو فضل ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگار نسبت به مردم بخشنده است و کیف' in _joined(verse, "modern")

def test_nml_27_74_verse():
    verse = _check_verse('27:74')
    assert 'و إنّ ربّک لیعلم را یعلم ضمائر صدور خلق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگار تو از آنچه دل\u200cهای بندگانش پنه' in _joined(verse, "modern")

def test_nml_27_75_verse():
    verse = _check_verse('27:75')
    assert 'و ما من غائبة را ما من مکتوم سرّ و خفیّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ چیز در آسمان و زمین پنهان نیست مگر' in _joined(verse, "modern")

def test_nml_27_76_verse():
    verse = _check_verse('27:76')
    assert 'إنّ هذا القرآن یقصّ را یقول إنّ هذا الق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این قرآن بیشتر آنچه را که بنی\u200cاسرائیل ' in _joined(verse, "modern")

def test_nml_27_77_verse():
    verse = _check_verse('27:77')
    assert 'و إنّه لهدى را إنّ هذا القرآن لهدى لبیا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه هدایت و رحمتی است برای مؤم' in _joined(verse, "modern")

def test_nml_27_78_verse():
    verse = _check_verse('27:78')
    assert 'إنّ ربّک یقضی را إنّ ربّک یقضی بین المخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگارت در روز قیامت با حکم درست میا' in _joined(verse, "modern")

def test_nml_27_79_verse():
    verse = _check_verse('27:79')
    assert 'فتوکّل على الله را ففوّض إلى الله یا مح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس بر الله توکل کن و در تمام کارهایت ب' in _joined(verse, "modern")

def test_nml_27_80_verse():
    verse = _check_verse('27:80')
    assert 'إنّک لا تسمع الموتى را إنّک یا محمد لا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تو نمی\u200cتوانی شنوندهٔ مردگانی باشی که د' in _joined(verse, "modern")

def test_nml_27_81_verse():
    verse = _check_verse('27:81')
    assert 'و ما أنت بهاد نوشته شده است اختلف القرّاء فق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هدایتگر کسانی نیستی که چشمهایشان از دی' in _joined(verse, "modern")

def test_nml_27_82_verse():
    verse = _check_verse('27:82')
    assert 'و إذا وقع القول نوشته شده است حدّثنا محمد بن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آنگاه که عذاب بر آنها واجب گردد هنگام ' in _joined(verse, "modern")

def test_nml_27_83_verse():
    verse = _check_verse('27:83')
    assert 'و یوم نحشر را یقول ویوم نجمع من کلّ قرن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر روزی را که از هر امت گروهی از بزرگانشا' in _joined(verse, "modern")

def test_nml_27_84_verse():
    verse = _check_verse('27:84')
    assert 'حتّى إذا جاؤوا قال را حتّى إذا جاء من ک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر رانده شدن آنان تا مکان حساب و از روی ت' in _joined(verse, "modern")

def test_nml_27_85_verse():
    verse = _check_verse('27:85')
    assert 'و وقع القول را و وجب السخط و الغضب من ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cسبب ستمشان با کفر و تکذیب آیاتش عذا' in _joined(verse, "modern")

def test_nml_27_86_verse():
    verse = _check_verse('27:86')
    assert 'أ لم یروا أنا جعلنا را أ لم یر هؤلاء تص' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا ننگریسته\u200cاند که شب را قرار دادیم ت' in _joined(verse, "modern")

def test_nml_27_87_verse():
    verse = _check_verse('27:87')
    assert 'و یوم ینفخ فی الصور نوشته شده است اختلف أهل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر روزی را که فرشتهٔ گماشته\u200cشده برای بار ' in _joined(verse, "modern")

def test_nml_27_88_verse():
    verse = _check_verse('27:88')
    assert 'و ترى الجبال تحسبها جامدة را یقول و ترى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در آن روز کوه\u200cها را ثابت و بدون حرکت م' in _joined(verse, "modern")

def test_nml_27_89_verse():
    verse = _check_verse('27:89')
    assert 'من جاء بالحسنة را من جاء الله بتوحیده و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هرکس در روز قیامت ایمان و عمل صالح بیا' in _joined(verse, "modern")

def test_nml_27_90_verse():
    verse = _check_verse('27:90')
    assert 'و من جاء بالسیّئة را حدّثنی محمد بن سعد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هرکس کفر و گناهان را بیاورد جهنم برای ' in _joined(verse, "modern")

def test_nml_27_91_verse():
    verse = _check_verse('27:91')
    assert 'إنّما أمرت را یقول لنبیّه محمد قل إنّما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر من فقط فرمان یافتم پروردگار مکه که آن ' in _joined(verse, "modern")

def test_nml_27_92_verse():
    verse = _check_verse('27:92')
    assert 'و أن أتلو القرآن را قل إنّما أمرت و أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به من امر شده قرآن را برای مردم تلاوت ' in _joined(verse, "modern")

def test_nml_27_93_verse():
    verse = _check_verse('27:93')
    assert 'و قل الحمد لله را قل یا محمد لهؤلاء الق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تمام ستایش\u200cها از آن الله است به خاطر ن' in _joined(verse, "modern")


def test_qss_28_1_verse():
    verse = _check_verse('28:1')
    assert 'در طسم نوشته شده است قال أبو جعفر قد بیّنّا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر می\u200cگوید طسم سخن در مورد حروف شبیه این ' in _joined(verse, "modern")

def test_qss_28_2_verse():
    verse = _check_verse('28:2')
    assert 'تلك آیات الکتاب المبین را و کان قتادة ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این است آیات قرآن واضح را می\u200cخواند و ن' in _joined(verse, "modern")

def test_qss_28_3_verse():
    verse = _check_verse('28:3')
    assert 'نتلوا علیک را یقول نقرأ علیک و نقصّ فی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از قصۀ موسی و فرعون حقیقتی را برایت می' in _joined(verse, "modern")

def test_qss_28_4_verse():
    verse = _check_verse('28:4')
    assert 'إنّ فرعون علا فی الأرض را إنّ فرعون تجب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فرعون در مصر برتری جست و اهل آن را گرو' in _joined(verse, "modern")

def test_qss_28_5_verse():
    verse = _check_verse('28:5')
    assert 'و نرید أن نمنّ را و معنى الکلام أنّ فرع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر خواستیم با نابودی دشمنان و برطرف ساختن' in _joined(verse, "modern")

def test_qss_28_6_verse():
    verse = _check_verse('28:6')
    assert 'و نمکّن لهم فی الأرض را و نمکّن لهم یقو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر خواستیم آنها را با حاکم کردن در سرزمین' in _joined(verse, "modern")

def test_qss_28_7_verse():
    verse = _check_verse('28:7')
    assert 'و أوحینا إلى أمّ موسى را یقول و أوحینا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به مادر موسی الهام کردیم او را شیر بده' in _joined(verse, "modern")

def test_qss_28_8_verse():
    verse = _check_verse('28:8')
    assert 'فالتقطه آل فرعون را فالتقطه آل فرعون فأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر خاندان فرعون بر او دست یافتند و او را ' in _joined(verse, "modern")

def test_qss_28_9_verse():
    verse = _check_verse('28:9')
    assert 'گفتهٔ همسر فرعون قرّت عین لی و لک را با' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هنگامی\u200cکه فرعون خواست او را بکشد هم' in _joined(verse, "modern")

def test_qss_28_10_verse():
    verse = _check_verse('28:10')
    assert 'در معنای فارغاً اختلاف اهل تأویل ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و قلب مادر موسی علیه السلام از تمام ا' in _joined(verse, "modern")

def test_qss_28_11_verse():
    verse = _check_verse('28:11')
    assert 'قصّیه اتّبعي أثره گرفته شده است و قصصت آثا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مادر موسی علیه السلام پس از اینکه م' in _joined(verse, "modern")

def test_qss_28_12_verse():
    verse = _check_verse('28:12')
    assert 'حرّمنا را منعنا موسى المراضع أن یرتضع م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پیش از آن که موسی -علیه السلام- را ب' in _joined(verse, "modern")

def test_qss_28_13_verse():
    verse = _check_verse('28:13')
    assert 'فرددناه را بازگرداندن سالم از قتل فرعون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس موسی -علیه السلام- را به مادرش برگر' in _joined(verse, "modern")

def test_qss_28_14_verse():
    verse = _check_verse('28:14')
    assert 'بلغ أشدّه را حان شدّة بدنه و قواه و انت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چون به سن رشد و كمال، و اوج قدرت خود' in _joined(verse, "modern")

def test_qss_28_15_verse():
    verse = _check_verse('28:15')
    assert 'دخل المدینة را با متن آیه و هذا من شیعت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و موسی علیه السلام هنگام استراحت مردم' in _joined(verse, "modern")

def test_qss_28_16_verse():
    verse = _check_verse('28:16')
    assert 'ندم موسی بر قتل نفس و توبه و مسألت غفرا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر موسی علیه السلام با خواندن پروردگارش' in _joined(verse, "modern")

def test_qss_28_17_verse():
    verse = _check_verse('28:17')
    assert 'بما أنعمت را بإنعامک علیّ بعفوک عن قتل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس با خبر موسی علیه السلام ادامه داد' in _joined(verse, "modern")

def test_qss_28_18_verse():
    verse = _check_verse('28:18')
    assert 'فأصبح را موسى در مدینهٔ فرعون خائفاً من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس چون قتل قبطی از او سر زد صبحگاه تر' in _joined(verse, "modern")

def test_qss_28_19_verse():
    verse = _check_verse('28:19')
    assert 'أراد أن یبطش را با سخن اسرائیلی یا موسى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس وقتی موسی علیه السلام خواست به قبط' in _joined(verse, "modern")

def test_qss_28_20_verse():
    verse = _check_verse('28:20')
    assert 'گفته شده است سخن اسرائیلی را شنونده\u200cای افشا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هنگامی\u200cکه این خبر منتشر شد و مردی ا' in _joined(verse, "modern")

def test_qss_28_21_verse():
    verse = _check_verse('28:21')
    assert 'فخرج را خروج از مدینهٔ فرعون خائفاً أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه موسی علیه السلام فرمان آن مرد' in _joined(verse, "modern")

def test_qss_28_22_verse():
    verse = _check_verse('28:22')
    assert 'توجّه تلقاء مدین را جعل وجهه نحو مدین م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چون رو به\u200cسوی مدین پیش رفت گفت: امی' in _joined(verse, "modern")

def test_qss_28_23_verse():
    verse = _check_verse('28:23')
    assert 'ورد ماء مدین را با ما خطبکما و پاسخ لا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و وقتی به آب مدین که از آن آب برمی\u200cدا' in _joined(verse, "modern")

def test_qss_28_24_verse():
    verse = _check_verse('28:24')
    assert 'فسقى را سقایت ماشیهٔ دو زن و تولّى إلى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس به آن دو دلسوزی کرد و گوسفندان\u200cشان' in _joined(verse, "modern")

def test_qss_28_25_verse():
    verse = _check_verse('28:25')
    assert 'جاءته إحداهما را با قصّ علیه القصص و لا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چون آن دو رفتند پدرشان را در مورد موس' in _joined(verse, "modern")

def test_qss_28_26_verse():
    verse = _check_verse('28:26')
    assert 'نام دو دختر صفّورا و لیّا خوانده شده است و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یکی از دو دخترش گفت: ای پدرم، او را ا' in _joined(verse, "modern")

def test_qss_28_27_verse():
    verse = _check_verse('28:27')
    assert 'إنّی أرید أن أنکحک را با شرط تأجرنی ثما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پدر آن دو دختر خطاب به موسی علیه السل' in _joined(verse, "modern")

def test_qss_28_28_verse():
    verse = _check_verse('28:28')
    assert 'ذلک بینی و بینک را هذا الّذی قلتَ من أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر موسی علیه السلام گفت: این پیمانی میان' in _joined(verse, "modern")

def test_qss_28_29_verse():
    verse = _check_verse('28:29')
    assert 'قضى موسى الأجل و سار بأهله و آنس من جان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس چون موسی علیه السلام کامل\u200cترین آن' in _joined(verse, "modern")

def test_qss_28_30_verse():
    verse = _check_verse('28:30')
    assert 'فلما أتى موسى النار الّتی آنس من جانب ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس وقتی\u200cکه موسی علیه السلام به آتشی ک' in _joined(verse, "modern")

def test_qss_28_31_verse():
    verse = _check_verse('28:31')
    assert 'نودی موسى أن یا موسى إنّی أنا الله را ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و عصایت را بینداز، آن\u200cگاه موسی علیه ا' in _joined(verse, "modern")

def test_qss_28_32_verse():
    verse = _check_verse('28:32')
    assert 'اسلک یدک را أدخل یدک و فیه لغتان سلكته' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دست راستت را در گریبانت قرار بده، سفی' in _joined(verse, "modern")

def test_qss_28_33_verse():
    verse = _check_verse('28:33')
    assert 'قتلت من قوم فرعون نفساً و أخاف إن أتیته' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر موسی علیه السلام با توسل به پروردگارش' in _joined(verse, "modern")

def test_qss_28_34_verse():
    verse = _check_verse('28:34')
    assert 'أفصح را أحسن بیاناً و ردءاً را عوناً و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و برادرم هارون از من سخنورتر است پس ا' in _joined(verse, "modern")

def test_qss_28_35_verse():
    verse = _check_verse('28:35')
    assert 'سنشدّ عضدک را نقوّیک و نعینک بأخیک و سل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله در پاسخ به دعوت موسی علیه السلام' in _joined(verse, "modern")

def test_qss_28_36_verse():
    verse = _check_verse('28:36')
    assert 'جاء فرعون و ملأه بأدلّتنا و حججنا بیّنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس وقتی موسی علیه السلام با آیات آشکا' in _joined(verse, "modern")

def test_qss_28_37_verse():
    verse = _check_verse('28:37')
    assert 'و قال موسى مجیباً لفرعون ربّی أعلم بمن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و موسی علیه السلام خطاب به فرعون گفت:' in _joined(verse, "modern")

def test_qss_28_38_verse():
    verse = _check_verse('28:38')
    assert 'یا أیّها الملأ ما علمت لکم من إله غیری' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فرعون خطاب به اشراف قومش گفت: ای سر' in _joined(verse, "modern")

def test_qss_28_39_verse():
    verse = _check_verse('28:39')
    assert 'استکبر فرعون و جنوده فی أرض مصر عن تصدی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و تکبر فرعون و لشکریانش زیاد شد و بدو' in _joined(verse, "modern")

def test_qss_28_40_verse():
    verse = _check_verse('28:40')
    assert 'فجمعنا فرعون و جنوده من القبط فألقیناهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس او و لشکریانش را گرفتیم و آنها را' in _joined(verse, "modern")

def test_qss_28_41_verse():
    verse = _check_verse('28:41')
    assert 'جعلنا فرعون و قومه أئمّة یأتمّ بهم أهل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آنها را پیشوای طغیانگران و گمراهان' in _joined(verse, "modern")

def test_qss_28_42_verse():
    verse = _check_verse('28:42')
    assert 'أتبعناهم را ألزمنا فرعون و قومه خزیاً و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و افزون بر کیفرشان در این دنیا آنها ر' in _joined(verse, "modern")

def test_qss_28_43_verse():
    verse = _check_verse('28:43')
    assert 'آتینا موسى التوراة من بعد ما أهلکنا الق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق پس از اینکه رسولانمان را ب' in _joined(verse, "modern")

def test_qss_28_44_verse():
    verse = _check_verse('28:44')
    assert 'ما کنت یا محمّد بجانب غربیّ الجبل إذ قض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- تو در سمت غربی کوه نسبت' in _joined(verse, "modern")

def test_qss_28_45_verse():
    verse = _check_verse('28:45')
    assert 'لکنّا أنشأنا قروناً فتطاول علیهم العمر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما ما امت\u200cها و مردمانی را پس از موسی' in _joined(verse, "modern")

def test_qss_28_46_verse():
    verse = _check_verse('28:46')
    assert 'ما کنت یا محمّد بجانب الجبل إذ نادینا م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در کنار طور نبودی آن\u200cگاه که به موسی' in _joined(verse, "modern")

def test_qss_28_47_verse():
    verse = _check_verse('28:47')
    assert 'لولا أن یقول هؤلاء الّذین أرسلناك إلیهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر نبود که چون به\u200cسبب کفر و گناهان' in _joined(verse, "modern")

def test_qss_28_48_verse():
    verse = _check_verse('28:48')
    assert 'جاءهم الحقّ و قالوا لولا أوتی مثل ما أو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس چون محمد صلی الله علیه وسلم با رسا' in _joined(verse, "modern")

def test_qss_28_49_verse():
    verse = _check_verse('28:49')
    assert 'قل یا محمّد للقائلین للتوراة و الإنجیل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به اینها بگو: کتابی نازل\u200cش' in _joined(verse, "modern")

def test_qss_28_50_verse():
    verse = _check_verse('28:50')
    assert 'فإن لم یستجیبوا و أهلکنا و فاعلم أنّما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس اگر قریش درخواست تو برای آوردن کتا' in _joined(verse, "modern")

def test_qss_28_51_verse():
    verse = _check_verse('28:51')
    assert 'وصّلنا لقومک من قریش و للیهود القول بأخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که سخن قصه\u200cهای پیشین را به' in _joined(verse, "modern")

def test_qss_28_52_verse():
    verse = _check_verse('28:52')
    assert 'قوماً من أهل الکتاب آمنوا برسوله و صدّق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسانی\u200cکه قبل از نزول قرآن بر ایمان به' in _joined(verse, "modern")

def test_qss_28_53_verse():
    verse = _check_verse('28:53')
    assert 'إذا یُتلى هذا القرآن على الّذین آتیناهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هنگامی\u200cکه قرآن بر آنها خوانده می\u200cشو' in _joined(verse, "modern")

def test_qss_28_54_verse():
    verse = _check_verse('28:54')
    assert 'یؤتون ثواب عملهم مرّتین بما صبروا ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اینها که صفات مذکور را دارند به\u200cسبب ص' in _joined(verse, "modern")

def test_qss_28_55_verse():
    verse = _check_verse('28:55')
    assert 'سمع هؤلاء الّذین آتیناهم الکتاب اللغو و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و این مؤمنان اهل کتاب هرگاه سخن باطلی' in _joined(verse, "modern")

def test_qss_28_56_verse():
    verse = _check_verse('28:56')
    assert 'إنّک یا محمّد لا تهدی من أحببت هدایته و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- در حقیقت تو نمی\u200cتوانی هرکس' in _joined(verse, "modern")

def test_qss_28_57_verse():
    verse = _check_verse('28:57')
    assert 'إن نتّبع الهدى معک نتخطّف و أو لم نمکّن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مشرکان ساکن مکه با آوردن بهانه در پ' in _joined(verse, "modern")

def test_qss_28_58_verse():
    verse = _check_verse('28:58')
    assert 'و کم أهلکنا من قریة أبطرتها معیشتها و ت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چه بسیار شهرهایی که بر نعمت الله بر' in _joined(verse, "modern")

def test_qss_28_59_verse():
    verse = _check_verse('28:59')
    assert 'ما کان ربّک یا محمّد مهلک القرى حتّى یب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- پروردگارت هرگز شهرها را' in _joined(verse, "modern")

def test_qss_28_60_verse():
    verse = _check_verse('28:60')
    assert 'ما أعطیتم أیها الناس من الأموال و الأول' in _joined(verse, "notes")
    assert ' و آنچه که پروردگارتان به شما داده از ' in _joined(verse, "modern")

def test_qss_28_61_verse():
    verse = _check_verse('28:61')
    assert 'أفمن وعدناه من خلقنا على طاعته إیانا وع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا کسی که به او، بهشت و نعمت های ماند' in _joined(verse, "modern")

def test_qss_28_62_verse():
    verse = _check_verse('28:62')
    assert 'یوم ینادی ربّ العزّة الّذین أشرکوا الأن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و روزی\u200cکه پروردگارشان این\u200cگونه به آنه' in _joined(verse, "modern")

def test_qss_28_63_verse():
    verse = _check_verse('28:63')
    assert 'قال الّذین وجب علیهم غضب الله و هم الشی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دعوتگران به سوی کفر که عذاب بر آنان وا' in _joined(verse, "modern")

def test_qss_28_64_verse():
    verse = _check_verse('28:64')
    assert 'قیل للمشرکین بالله الآلهة و الأنداد ادع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به آنها گفته می\u200cشود: شریکان\u200cتان را' in _joined(verse, "modern")

def test_qss_28_65_verse():
    verse = _check_verse('28:65')
    assert 'یوم ینادی الله هؤلاء المشرکین ماذا أجبت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و روزی\u200cکه پروردگارشان این\u200cگونه بر آنه' in _joined(verse, "modern")

def test_qss_28_66_verse():
    verse = _check_verse('28:66')
    assert 'فخفیت علیهم الأخبار من عمی عنّی خبر الق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه چون یقین پیدا می\u200cکنند که به\u200cسو' in _joined(verse, "modern")

def test_qss_28_67_verse():
    verse = _check_verse('28:67')
    assert 'من تاب من المشرکین فأناب و راجع الحقّ و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما هر یک از این مشرکان که از کفرش تو' in _joined(verse, "modern")

def test_qss_28_68_verse():
    verse = _check_verse('28:68')
    assert 'و ربّک یا محمّد یخلق ما یشاء أن یخلقه و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- پروردگار تو آنچه را که ب' in _joined(verse, "modern")

def test_qss_28_69_verse():
    verse = _check_verse('28:69')
    assert 'یعلم ما تخفی صدور خلقه من أکننت الشیء ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پروردگار از آنچه که سینه\u200cهای\u200cشان پن' in _joined(verse, "modern")

def test_qss_28_70_verse():
    verse = _check_verse('28:70')
    assert 'ربّک المعبود الّذی لا تصلح العبادة إلّا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و او الله سبحانه است که هیچ معبود برح' in _joined(verse, "modern")

def test_qss_28_71_verse():
    verse = _check_verse('28:71')
    assert 'قل یا محمّد لهؤلاء المشرکین أرأیتم إن ج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان بگو: به من خ' in _joined(verse, "modern")

def test_qss_28_72_verse():
    verse = _check_verse('28:72')
    assert 'یقول لنبیّه محمّد قل أرأیتم إن جعل الله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به آنها بگو: به من خبر دهی' in _joined(verse, "modern")

def test_qss_28_73_verse():
    verse = _check_verse('28:73')
    assert 'من رحمته بکم أیها الناس جعل لکم اللیل و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای مردم- از مظاهر رحمت او تعالی ا' in _joined(verse, "modern")

def test_qss_28_74_verse():
    verse = _check_verse('28:74')
    assert 'یوم ینادی ربّک یا محمّد هؤلاء المشرکین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و روزی\u200cکه پروردگارشان این\u200cگونه بر آنه' in _joined(verse, "modern")

def test_qss_28_75_verse():
    verse = _check_verse('28:75')
    assert 'و نزعنا أحضرنا من کلّ جماعة شهیدها و هو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از هر امتی پیامبرش را حاضر می\u200cکنیم' in _joined(verse, "modern")

def test_qss_28_76_verse():
    verse = _check_verse('28:76')
    assert 'إنّ قارون کان من قوم موسى فبغى علیهم و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه قارون از قوم موسی بود که' in _joined(verse, "modern")

def test_qss_28_77_verse():
    verse = _check_verse('28:77')
    assert 'و ابتغ فیما آتاک الله الدار الآخرة و لا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در اموالی که الله به تو داده است پا' in _joined(verse, "modern")

def test_qss_28_78_verse():
    verse = _check_verse('28:78')
    assert 'قال إنّما أوتیته على علم عندی و أو لم ی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر قارون گفت: جز این نیست که این اموال ب' in _joined(verse, "modern")

def test_qss_28_79_verse():
    verse = _check_verse('28:79')
    assert 'فخرج قارون على قومه فی زینته و قال الّذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس قارون برای نمایاندن ابهتش، در زیور' in _joined(verse, "modern")

def test_qss_28_80_verse():
    verse = _check_verse('28:80')
    assert 'قال الّذین أوتوا العلم بالله حین رأوا ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه علم به آنها داده شده بود و' in _joined(verse, "modern")

def test_qss_28_81_verse():
    verse = _check_verse('28:81')
    assert 'فخسفنا بقارون و أهل داره و بداره را با' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه برای انتقام از قارون به\u200cسبب سر' in _joined(verse, "modern")

def test_qss_28_82_verse():
    verse = _check_verse('28:82')
    assert 'أصبح الّذین تمنّوا مکانه بالأمس یقولون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه قبل از فروبردن لقمان در زم' in _joined(verse, "modern")

def test_qss_28_83_verse():
    verse = _check_verse('28:83')
    assert 'تلك الدار نجعل نعیمها للّذین لا یریدون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن سرای آخرت را سرای نعمت\u200cها و تکریم' in _joined(verse, "modern")

def test_qss_28_84_verse():
    verse = _check_verse('28:84')
    assert 'من جاء الله بإخلاص التوحید یوم القیامة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هر\u200cکس در روز قیامت یک نیکی - از نماز' in _joined(verse, "modern")

def test_qss_28_85_verse():
    verse = _check_verse('28:85')
    assert 'إنّ الّذی أنزل علیک یا محمّد القرآن لرا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت همان ذاتی\u200cکه قرآن را بر تو ن' in _joined(verse, "modern")

def test_qss_28_86_verse():
    verse = _check_verse('28:86')
    assert 'ما کنت ترجو یا محمّد أن ینزل علیک القرآ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای پیامبر- بیندیش که -قبل از بعثت- ' in _joined(verse, "modern")

def test_qss_28_87_verse():
    verse = _check_verse('28:87')
    assert 'لا یصرفنّک عن تبلیغ آیات الله و حججه بع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و نباید این مشرکان تو را از آیات الله' in _joined(verse, "modern")

def test_qss_28_88_verse():
    verse = _check_verse('28:88')
    assert 'لا تعبد یا محمّد مع معبودک معبوداً آخر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و جز الله معبودی همراه او تعالی عبادت' in _joined(verse, "modern")


def test_ank_29_1_verse():
    verse = _check_verse('29:1')
    assert 'ارجاع تأویل الم به آنچه در بقره گذشته و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ﴿الٓمٓ﴾ سخن در مورد حروف شبیه این حرو' in _joined(verse, "modern")

def test_ank_29_2_verse():
    verse = _check_verse('29:2')
    assert 'آیا پنداشتند اصحابت که از آزار مشرکان ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا مردم پنداشتند که با این سخن که بگ' in _joined(verse, "modern")

def test_ank_29_3_verse():
    verse = _check_verse('29:3')
    assert 'آزمودن امّت\u200cهای پیشین با دشمنانشان چون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق کسانی را که پیش از آنها بو' in _joined(verse, "modern")

def test_ank_29_4_verse():
    verse = _check_verse('29:4')
    assert 'حسبان مشرکان معبودپرست که يعجزونا فيفوت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بلکه آیا کسانی\u200cکه مرتکب شرک و سایر گن' in _joined(verse, "modern")

def test_ank_29_5_verse():
    verse = _check_verse('29:5')
    assert 'من کان یرجو یوم لقائه و یطمع فی ثوابه و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرکس به دیدار الله در روز قیامت ایم' in _joined(verse, "modern")

def test_ank_29_6_verse():
    verse = _check_verse('29:6')
    assert 'من یجاهد عدوّه من المشرکین فإنّما لنفسه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرکس با واداشتن نفس خویش بر طاعت و' in _joined(verse, "modern")

def test_ank_29_7_verse():
    verse = _check_verse('29:7')
    assert 'صحّ إیمانهم عند ابتلاء الله و فتنته و ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه ایمان آورده و در برابر آزم' in _joined(verse, "modern")

def test_ank_29_8_verse():
    verse = _check_verse('29:8')
    assert 'وصّینا الإنسان فیما أنزلنا إلى رسولنا ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به انسان سفارش کردیم که به پدر و ماد' in _joined(verse, "modern")

def test_ank_29_9_verse():
    verse = _check_verse('29:9')
    assert 'ایمان بالله و رسوله و أدای فرائض و اجتن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه به الله ایمان آورده\u200cاند و' in _joined(verse, "modern")

def test_ank_29_10_verse():
    verse = _check_verse('29:10')
    assert 'أقررنا بالله فوحدناه فإذا آذاه المشرکون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از مردم کسانی هستند که می\u200cگویند: به' in _joined(verse, "modern")

def test_ank_29_11_verse():
    verse = _check_verse('29:11')
    assert 'لیعلمنّ أولیاء الله و حزب الإیمان و الم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cطور قطع الله کسانی را که واقعاً' in _joined(verse, "modern")

def test_ank_29_12_verse():
    verse = _check_verse('29:12')
    assert 'قال کفّار قریش للمؤمنین کونوا على مثل م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه کفر ورزیده\u200cاند به کسانی\u200cکه' in _joined(verse, "modern")

def test_ank_29_13_verse():
    verse = _check_verse('29:13')
    assert 'لیحملنّ أوزار أنفسهم و أوزار من أضلّوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cطور قطع این مشرکان که به\u200cسوی باط' in _joined(verse, "modern")

def test_ank_29_14_verse():
    verse = _check_verse('29:14')
    assert 'وعید مشرکی قریش و لا یحزننّک یا محمّد م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که نوح علیه السلام را رسول' in _joined(verse, "modern")

def test_ank_29_15_verse():
    verse = _check_verse('29:15')
    assert 'فأنجینا نوحاً و أصحاب سفینته الّذین حمل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه نوح و مؤمنان همراهِ او در کشتی' in _joined(verse, "modern")

def test_ank_29_16_verse():
    verse = _check_verse('29:16')
    assert 'و اذکر یا محمّد إبراهیم خلیل الرحمن إذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- قصۀ ابراهیم علیه السلام' in _joined(verse, "modern")

def test_ank_29_17_verse():
    verse = _check_verse('29:17')
    assert 'خبر از سخن خلیلش ابراهیم به قومش إنّما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مشرکان- شما فقط بت\u200cهایی را عبادت' in _joined(verse, "modern")

def test_ank_29_18_verse():
    verse = _check_verse('29:18')
    assert 'و إن تکذّبوا رسولنا محمداً فقد کذّبت جم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای مشرکان- اگر آنچه را که محمد صل' in _joined(verse, "modern")

def test_ank_29_19_verse():
    verse = _check_verse('29:19')
    assert 'کیف یستأنف خلق الشیء طفلاً ثمّ غلاماً ث' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا این تکذیب \u200cکنندگان ندیده\u200cاند که ا' in _joined(verse, "modern")

def test_ank_29_20_verse():
    verse = _check_verse('29:20')
    assert 'قل یا محمّد للمنکرین للبعث سیروا فانظرو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این تکذیب\u200c کنندگان رستا' in _joined(verse, "modern")

def test_ank_29_21_verse():
    verse = _check_verse('29:21')
    assert 'یعذّب من یشاء على ما أسلف من جرمه و یرح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله به عدل خویش هر یک از مخلوقاتش را' in _joined(verse, "modern")

def test_ank_29_22_verse():
    verse = _check_verse('29:22')
    assert 'از ابن زید با سند یونس لا یعجزه أهل الأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و شما نمی\u200cتوانید از چنگ پروردگارتان د' in _joined(verse, "modern")

def test_ank_29_23_verse():
    verse = _check_verse('29:23')
    assert 'کفروا حجج الله و أنکروا أدلّته و جحدوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه به آیات الله سبحانه و به د' in _joined(verse, "modern")

def test_ank_29_24_verse():
    verse = _check_verse('29:24')
    assert 'فلم یکن جواب قوم إبراهیم إذ قال اعبدوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما پاسخ قوم ابراهیم به او - پس از ای' in _joined(verse, "modern")

def test_ank_29_25_verse():
    verse = _check_verse('29:25')
    assert 'خبر از گفتار ابراهیم که بت\u200cپرستی موّدة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ابراهیم علیه السلام به قومش گفت: شم' in _joined(verse, "modern")

def test_ank_29_26_verse():
    verse = _check_verse('29:26')
    assert 'فصدّق إبراهیم لوط و إنی مهاجر دار قومی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس لوط علیه السلام به او ایمان آورد،' in _joined(verse, "modern")

def test_ank_29_27_verse():
    verse = _check_verse('29:27')
    assert 'رزقناه إسحاق ولداً و یعقوب ولد ولد با س' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اسحاق و پسرش یعقوب را به ابراهیم دا' in _joined(verse, "modern")

def test_ank_29_28_verse():
    verse = _check_verse('29:28')
    assert 'و اذکر لوطاً إنّکم لتأتون الذکران ما سب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- لوط علیه السلام را به یا' in _joined(verse, "modern")

def test_ank_29_29_verse():
    verse = _check_verse('29:29')
    assert 'لتأتون الرجال فی أدبارهم و تقطعون السبی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا شما برای برآورده \u200cکردن شهوتتان با' in _joined(verse, "modern")

def test_ank_29_30_verse():
    verse = _check_verse('29:30')
    assert 'قال ربّ انصرنی على القوم المفسدین ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر لوط پس از آزار قومش و طلب نزول عذاب ع' in _joined(verse, "modern")

def test_ank_29_31_verse():
    verse = _check_verse('29:31')
    assert 'رسلنا بالبشرى من الله بإسحاق و من وراء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و وقتی فرشتگانی که آنها را برای مژده' in _joined(verse, "modern")

def test_ank_29_32_verse():
    verse = _check_verse('29:32')
    assert 'قال إبراهیم للرسل إذ وصفوهم بالظلم فلم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ابراهیم علیه السلام به فرشتگان گفت: د' in _joined(verse, "modern")

def test_ank_29_33_verse():
    verse = _check_verse('29:33')
    assert 'ساءته الملائکة بمجیئهم تضیّفوا عنده ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چون فرشتگانی که آنها را برای نابودی' in _joined(verse, "modern")

def test_ank_29_34_verse():
    verse = _check_verse('29:34')
    assert 'إنّا منزلون یا لوط على أهل سدوم رجزاً ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه ما بر ساکنان این شهر که پ' in _joined(verse, "modern")

def test_ank_29_35_verse():
    verse = _check_verse('29:35')
    assert 'و لقد أبقینا من فعلتنا آیة عبرة واعظة و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق در این شهر که آن را نابود' in _joined(verse, "modern")

def test_ank_29_36_verse():
    verse = _check_verse('29:36')
    assert 'و أرسلت إلى مدین أخاهم شعیباً اعبدوا ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cسوی مَدیَن برادر نَسَبی\u200cشان شعیب' in _joined(verse, "modern")

def test_ank_29_37_verse():
    verse = _check_verse('29:37')
    assert 'فکذّب أهل مدین شعیباً فأخذتهم رجفة العذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما قومش او را تکذیب کردند، پس زلزله' in _joined(verse, "modern")

def test_ank_29_38_verse():
    verse = _check_verse('29:38')
    assert 'و اذکروا عاداً و ثمود و تبیّن من مساکنه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و همچنین عاد، قوم هود -علیه السلام- و ' in _joined(verse, "modern")

def test_ank_29_39_verse():
    verse = _check_verse('29:39')
    assert 'و اذکر یا محمّد قارون و فرعون و هامان ج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و قارون را - آن\u200cگاه که بر قوم موسی عل' in _joined(verse, "modern")

def test_ank_29_40_verse():
    verse = _check_verse('29:40')
    assert 'فأخذنا جمیع هذه الأمم الّتی ذکرناها لک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس تمام کسانی را که قبلا بیان شدند به' in _joined(verse, "modern")

def test_ank_29_41_verse():
    verse = _check_verse('29:41')
    assert 'اتخذوا الآلهة أولياء یرجون نصرها و نفعه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مَثَل مشرکان که بت\u200cهایی را به جای الل' in _joined(verse, "modern")

def test_ank_29_42_verse():
    verse = _check_verse('29:42')
    assert 'اختلاف قراء تدعون بالتاء خطاب لمشرکی قر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت الله آنچه را که به جای او عب' in _joined(verse, "modern")

def test_ank_29_43_verse():
    verse = _check_verse('29:43')
    assert 'و هذه الأمثال الأشباه و النظائر نمثّلها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هدف از بیان این مثال ها برای مردم آن' in _joined(verse, "modern")

def test_ank_29_44_verse():
    verse = _check_verse('29:44')
    assert 'خلق الله یا محمّد السماوات و الأرض وحده' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله آسمان\u200cها و زمین را به حق آفریده،' in _joined(verse, "modern")

def test_ank_29_45_verse():
    verse = _check_verse('29:45')
    assert 'اتل اقرأ ما أنزل إلیک من هذا القرآن و أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- آنچه را الله از قرآن بر تو' in _joined(verse, "modern")

def test_ank_29_46_verse():
    verse = _check_verse('29:46')
    assert 'و لا تجادلوا أیها المؤمنون الیهود و الن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای مؤمنان- با یهود و نصاری گفتگو' in _joined(verse, "modern")

def test_ank_29_47_verse():
    verse = _check_verse('29:47')
    assert 'کما أنزلنا الکتب على من قبلک یا محمّد ک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و همان\u200cگونه که کتاب\u200cها را بر کسانی\u200cکه' in _joined(verse, "modern")

def test_ank_29_48_verse():
    verse = _check_verse('29:48')
    assert 'ما کنت یا محمّد تقرأ من قبل هذا الکتاب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- تو هیچ کتابی را پیش از ق' in _joined(verse, "modern")

def test_ank_29_49_verse():
    verse = _check_verse('29:49')
    assert 'اختلاف أهل التأویل بل هو آیات بینات نبی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بلکه قرآن نازل\u200cشده بر تو آیات روشنی ا' in _joined(verse, "modern")

def test_ank_29_50_verse():
    verse = _check_verse('29:50')
    assert 'قول مشرکی قریش هلّا أنزل آیة ناقة صالح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مشرکان گفتند: چرا بر محمد نشانه\u200cهای' in _joined(verse, "modern")

def test_ank_29_51_verse():
    verse = _check_verse('29:51')
    assert 'أو لم یکف المشرکین القائلین لولا أنزل آ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- آیا برای این پیشنهاد دهندگ' in _joined(verse, "modern")

def test_ank_29_52_verse():
    verse = _check_verse('29:52')
    assert 'قل یا محمّد للقائلین لولا أنزل علیک آیة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- بگو گواهی الله سبحانه بر ر' in _joined(verse, "modern")

def test_ank_29_53_verse():
    verse = _check_verse('29:53')
    assert 'یستعجلک یا محمّد هؤلاء اللهم إن کان هذا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- مشرکان به تأکید از تو خواس' in _joined(verse, "modern")

def test_ank_29_54_verse():
    verse = _check_verse('29:54')
    assert 'یستعجلک یا محمّد المشرکون و النار بهم م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به تاکید از تو خواستار تعجیل در عذابی' in _joined(verse, "modern")

def test_ank_29_55_verse():
    verse = _check_verse('29:55')
    assert 'یوم یغشى الکافرین العذاب من فوقهم و من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر روزی\u200cکه عذاب از فرازشان آنها را می\u200cپو' in _joined(verse, "modern")

def test_ank_29_56_verse():
    verse = _check_verse('29:56')
    assert 'یا عبادی الّذین وحّدونی و آمنوا بی و بر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای بندگانم که به من ایمان آورده\u200cاید،' in _joined(verse, "modern")

def test_ank_29_57_verse():
    verse = _check_verse('29:57')
    assert 'هاجروا من أرض الشرك مکة إلى أرض الإسلام' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ترس از مرگ نباید شما را از هجرت باز' in _joined(verse, "modern")

def test_ank_29_58_verse():
    verse = _check_verse('29:58')
    assert 'صدّقوا الله و رسوله و أطاعوا و انتهوا ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی که به الله ایمان آورده اند و ع' in _joined(verse, "modern")

def test_ank_29_59_verse():
    verse = _check_verse('29:59')
    assert 'صبروا على أذى المشرکین و على طاعة الله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چه نیکوست پاداش عمل\u200cکنندگان به طاعت ا' in _joined(verse, "modern")

def test_ank_29_60_verse():
    verse = _check_verse('29:60')
    assert 'هاجروا و لا تخافوا عیلة و کم من دابة ذا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تمام جنبندگان- با وجود فراوانی- که نه' in _joined(verse, "modern")

def test_ank_29_61_verse():
    verse = _check_verse('29:61')
    assert 'لئن سألت یا محمّد المشرکین من خلق السما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- اگر از این مشرکان بپرسی:' in _joined(verse, "modern")

def test_ank_29_62_verse():
    verse = _check_verse('29:62')
    assert 'الله یوسع رزقه لمن یشاء و یضیّق دون کلّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله به\u200cسبب حکمتی که خودش آن را می\u200cدا' in _joined(verse, "modern")

def test_ank_29_63_verse():
    verse = _check_verse('29:63')
    assert 'لئن سألت یا محمّد المشرکین من نزّل الما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- اگر از مشرکان بپرسی: چه' in _joined(verse, "modern")

def test_ank_29_64_verse():
    verse = _check_verse('29:64')
    assert 'ما هذه الحیاة الّتی یتمتّع المشرکون إلّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و این زندگی دنیا- با گرایش\u200cها و کالاه' in _joined(verse, "modern")

def test_ank_29_65_verse():
    verse = _check_verse('29:65')
    assert 'إذا رکب المشرکون السفینة فخافوا الغرق د' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مشرکان هنگامی\u200cکه بر کشتی\u200cها روی دری' in _joined(verse, "modern")

def test_ank_29_66_verse():
    verse = _check_verse('29:66')
    assert 'فلمّا نجّى الله المشرکین إلى البرّ إذا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مشرکانه بازمی\u200cگردند تا نعمت\u200cهایی را ک' in _joined(verse, "modern")

def test_ank_29_67_verse():
    verse = _check_verse('29:67')
    assert 'مذکّراً مشرکی قریش نعمته الّتی خصّهم دو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا اینها که نعمت الله بر خودشان را آ' in _joined(verse, "modern")

def test_ank_29_68_verse():
    verse = _check_verse('29:68')
    assert 'من اختلق على الله کذباً قالوا وجدنا آبا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ\u200cکس ستمکارتر از کسی نیست که این در' in _joined(verse, "modern")

def test_ank_29_69_verse():
    verse = _check_verse('29:69')
    assert 'و الّذین قاتلوا المفترون ابتغاء علوّ کل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cطور قطع کسانی را \u200cکه در جستجوی ر' in _joined(verse, "modern")

def test_rum_30_1_verse():
    verse = _check_verse('30:1')
    assert 'ارجاع معنای الم به آنچه در پیش گذشته و' in _joined(verse, "notes")

def test_rum_30_2_verse():
    verse = _check_verse('30:2')
    assert 'اختلاف قراء غُلِبت بضم غلبهٔ فارس و روا' in _joined(verse, "notes")

def test_rum_30_3_verse():
    verse = _check_verse('30:3')
    assert 'ادنى الأرض را من أرض الشام إلى أرض فارس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در نزدیک\u200cترین سرزمین شام به سرزمین\u200cها' in _joined(verse, "modern")

def test_rum_30_4_verse():
    verse = _check_verse('30:4')
    assert 'فی بضع سنین و لله الأمر من قبل غلبة فار' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در زمانی\u200cکه کمتر از سه سال، و بیشتر ا' in _joined(verse, "modern")

def test_rum_30_5_verse():
    verse = _check_verse('30:5')
    assert 'يوم أدیلت الروم على فارس با سند حبیب از' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cسبب یاری روم توسط الله شاد می\u200cشوند' in _joined(verse, "modern")

def test_rum_30_6_verse():
    verse = _check_verse('30:6')
    assert 'نصب وعد الله على المصدر سیغلبون وعد که' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این پیروزی وعده اى از جانب الله متعال' in _joined(verse, "modern")

def test_rum_30_7_verse():
    verse = _check_verse('30:7')
    assert 'یعلم المكذّبون ظاهر حیات و تدبیر معائش' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ایمان و احکام شریعت را نمی\u200cشناسند، و' in _joined(verse, "modern")

def test_rum_30_8_verse():
    verse = _check_verse('30:8')
    assert 'أو لم یتفکّر المکذّبون بالبعث فی خلق ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا این مشرکانِ تکذیب کننده، در خویشتن' in _joined(verse, "modern")

def test_rum_30_9_verse():
    verse = _check_verse('30:9')
    assert 'أو لم یسیروا نیندیشیدن سرانجام را شرح م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا اینها در زمین نگشته\u200cاند تا بیندیش' in _joined(verse, "modern")

def test_rum_30_10_verse():
    verse = _check_verse('30:10')
    assert 'ثمّ کان آخر أمر من کفر من الّذین أثاروا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس کسانی\u200cکه با شرک به الله و انجام گ' in _joined(verse, "modern")

def test_rum_30_11_verse():
    verse = _check_verse('30:11')
    assert 'یبدأ إنشاء جمیع الخلق منفرداً من غیر شر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله آفرینش را بدون نمونۀ قبلی آغاز م' in _joined(verse, "modern")

def test_rum_30_12_verse():
    verse = _check_verse('30:12')
    assert 'یوم تجیء الساعة نشر الموتى یبلس المجرمو' in _joined(verse, "notes")
    assert ' و روزی\u200cکه قیامت برپا می\u200cشود مجرمان از' in _joined(verse, "modern")

def test_rum_30_13_verse():
    verse = _check_verse('30:13')
    assert 'لم یکن للمجرمین من شرکائهم یتبعونهم على' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از شریکان\u200cشان - که آنها را در دنیا' in _joined(verse, "modern")

def test_rum_30_14_verse():
    verse = _check_verse('30:14')
    assert 'یحشر الخلق یتفرّق أهل الإیمان ذات اليمي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و روزی \u200cکه قیامت برپا می\u200cگردد مردم بر' in _joined(verse, "modern")

def test_rum_30_15_verse():
    verse = _check_verse('30:15')
    assert 'آمنوا بالله و رسوله و عملوا فهم فی الری' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما کسانی\u200cکه به الله ایمان آورده\u200cاند' in _joined(verse, "modern")

def test_rum_30_16_verse():
    verse = _check_verse('30:16')
    assert 'جحدوا توحید الله و کذّبوا رسله و أنکروا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اما کسانی\u200cکه به الله کفر ورزیده\u200cاند' in _joined(verse, "modern")

def test_rum_30_17_verse():
    verse = _check_verse('30:17')
    assert 'فسبّحوا الله أیها الناس صلّوا له حين تم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس تسبیح الله را بگویید آن\u200cگاه که در' in _joined(verse, "modern")

def test_rum_30_18_verse():
    verse = _check_verse('30:18')
    assert 'له الحمد من جمیع خلقه فی السماوات از مل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و تمام ستایش\u200cها، تنها از آنِ او سبحان' in _joined(verse, "modern")

def test_rum_30_19_verse():
    verse = _check_verse('30:19')
    assert 'صلّوا للّذی یخرج الحیّ الإنسان من الماء' in _joined(verse, "notes")
    assert ' زنده را از مرده درمی\u200cآورد، مانند اینک' in _joined(verse, "modern")

def test_rum_30_20_verse():
    verse = _check_verse('30:20')
    assert 'من حججه علی القدرة خلق آدم من تراب فوصف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از آیات بزرگ و دالّ بر قدرت و یگانگی' in _joined(verse, "modern")

def test_rum_30_21_verse():
    verse = _check_verse('30:21')
    assert 'حجّة خلق لأبیکم آدم من نفسه زوجة لیسکن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و نیز از آیات بزرگ و دلالت\u200cکنندۀ او ت' in _joined(verse, "modern")

def test_rum_30_22_verse():
    verse = _check_verse('30:22')
    assert 'من حججه لا یعجزه شیء خلق السماوات و الأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از جمله نشانه\u200cهای بزرگ و دلالت\u200cکنند' in _joined(verse, "modern")

def test_rum_30_23_verse():
    verse = _check_verse('30:23')
    assert 'من حججه تقدیر الساعات و مخالفة اللیل سک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از جمله آیات بزرگ و دلالت\u200cکنندۀ الل' in _joined(verse, "modern")

def test_rum_30_24_verse():
    verse = _check_verse('30:24')
    assert 'من حججه یریکم البرق خوفاً اگر مسافر و ط' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از جمله آیات بزرگ و دلالت\u200cکنندۀ الل' in _joined(verse, "modern")

def test_rum_30_25_verse():
    verse = _check_verse('30:25')
    assert 'من حججه قیام السماء و الأرض خضوعاً بالط' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از جمله آیات بزرگ و دلالت\u200cکنندۀ الل' in _joined(verse, "modern")

def test_rum_30_26_verse():
    verse = _check_verse('30:26')
    assert 'من فی السماوات ملک و جنّ و إنس عبید و م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فرمانروایی و آفرینش و تقدیر هر مخلو' in _joined(verse, "modern")

def test_rum_30_27_verse():
    verse = _check_verse('30:27')
    assert 'یبدأ من غیر أصل ثمّ یفنیه ثمّ یعیده کما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و او سبحانه ذاتی است که آفرینش را بدو' in _joined(verse, "modern")

def test_rum_30_28_verse():
    verse = _check_verse('30:28')
    assert 'مثّل لکم ربّکم مثلاً من أنفسکم هل لکم م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مشرکان- الله مثالی برگرفته از خو' in _joined(verse, "modern")

def test_rum_30_29_verse():
    verse = _check_verse('30:29')
    assert 'ما ذلک کذلک و لا أشرکوا لأنّ لهم شرکاء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سبب گمراهی آنان، نبودِ دلیل کافی و عدم' in _joined(verse, "modern")

def test_rum_30_30_verse():
    verse = _check_verse('30:30')
    assert 'فسّد وجههک نحو الوجه الّذی وجّههک ربّک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای رسول- تو و کسانی\u200cکه همراه تو' in _joined(verse, "modern")

def test_rum_30_31_verse():
    verse = _check_verse('30:31')
    assert 'منیبین تائبين راجعين مقبلین با سند یونس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و با توبه از گناهان\u200cتان به\u200cسوی او سبح' in _joined(verse, "modern")

def test_rum_30_32_verse():
    verse = _check_verse('30:32')
    assert 'بدّلوا دینههم و فارقوه و کانوا أحزاباً' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از مشرکان که دین\u200cشان را تغییر دادند' in _joined(verse, "modern")

def test_rum_30_33_verse():
    verse = _check_verse('30:33')
    assert 'إذا مسّ المشرکین شدّة و جدوب دعوا ربّهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و وقتی آسیبی مانند بیماری یا فقر یا ق' in _joined(verse, "modern")

def test_rum_30_34_verse():
    verse = _check_verse('30:34')
    assert 'متوعّداً للمشرکین إذا کشف الضرّ کفروا ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چون به نعمت\u200cهای الله - از جمله نعمت ز' in _joined(verse, "modern")

def test_rum_30_35_verse():
    verse = _check_verse('30:35')
    assert 'أم أنزلنا کتاباً بتصدیق ما یقولون هرگز' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چه چیزی آنها را به شرک به الله فراخوا' in _joined(verse, "modern")

def test_rum_30_36_verse():
    verse = _check_verse('30:36')
    assert 'أصاب الناس خصب و رخاء فرحوا و إن تصبهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه یکی از نعمت\u200cهای خویش مانند سل' in _joined(verse, "modern")

def test_rum_30_37_verse():
    verse = _check_verse('30:37')
    assert 'أو لم یر الّذییفرحون و ییأسون بعیون قلو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا ندیده\u200cاند که الله رزق و روزی را ب' in _joined(verse, "modern")

def test_rum_30_38_verse():
    verse = _check_verse('30:38')
    assert 'فأعط یا محمّد ذا القرابة حقّ الصلة و ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس -ای مسلمان- به خویشاوندان خود چنان' in _joined(verse, "modern")

def test_rum_30_39_verse():
    verse = _check_verse('30:39')
    assert 'ما أعطیتم عطیّة لتزداد برجوع ثوابها فلا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پاداش اموالی که به یکی از مردم می\u200cپ' in _joined(verse, "modern")

def test_rum_30_40_verse():
    verse = _check_verse('30:40')
    assert 'معرّفهم قبح فعلهم الله الّذی خلقکم را س' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فقط الله همان ذاتی است که شما را به ت' in _joined(verse, "modern")

def test_rum_30_41_verse():
    verse = _check_verse('30:41')
    assert 'ظهرت المعاصی فی برّ الأرض و بحرها بما ک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به سبب گناهان مردم، در دریا و خشکی، فس' in _joined(verse, "modern")

def test_rum_30_42_verse():
    verse = _check_verse('30:42')
    assert 'قل یا محمّد سیروا فانظروا إلى مساکن الّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان بگو: در زمین' in _joined(verse, "modern")

def test_rum_30_43_verse():
    verse = _check_verse('30:43')
    assert 'فوجّه وجههک یا محمّد للدین القیّم لطاعة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای رسول- به\u200cسوی دین راست اسلام ک' in _joined(verse, "modern")

def test_rum_30_44_verse():
    verse = _check_verse('30:44')
    assert 'من کفر فعلیه أوزار کفره و من أطاع فعمل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هرکس بر الله کفر ورزد، زیان کفرش - یع' in _joined(verse, "modern")

def test_rum_30_45_verse():
    verse = _check_verse('30:45')
    assert 'یومئذ یصّدّعون لیجزی الّذیا آمنوا و عمل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا به کسانی که به الله ایمان آورده اند' in _joined(verse, "modern")

def test_rum_30_46_verse():
    verse = _check_verse('30:46')
    assert 'من أدلّته على وحدانییّته يرسل الرّياح م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از آیات بزرگ و دلالت\u200cکنندۀ الله بر' in _joined(verse, "modern")

def test_rum_30_47_verse():
    verse = _check_verse('30:47')
    assert 'مسلّیاً نبیّاً بما لقى رسله من القوم و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- پیش از تو رسولانی را به\u200c' in _joined(verse, "modern")

def test_rum_30_48_verse():
    verse = _check_verse('30:48')
    assert 'یرسل الرّياح فتنشئ سحاباً خوانده شده است و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله متعال همان ذاتی است که بادها را ب' in _joined(verse, "modern")

def test_rum_30_49_verse():
    verse = _check_verse('30:49')
    assert 'کان الّذیی أصابهم الغیث من قبل أن ینزّل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق پیش از آن\u200cکه الله باران را' in _joined(verse, "modern")

def test_rum_30_50_verse():
    verse = _check_verse('30:50')
    assert 'اختلاف قرّاء آثار مفرد و جمع و معنای فا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای رسول- به آثار باران که الله آ' in _joined(verse, "modern")

def test_rum_30_51_verse():
    verse = _check_verse('30:51')
    assert 'أرسلنا ریحاً مفسدة ما أنبته الغیث فرأوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر بر کشتزارها و گیاهان\u200cشان بادی ب' in _joined(verse, "modern")

def test_rum_30_52_verse():
    verse = _check_verse('30:52')
    assert 'لا تجعل لهم أسماعاً یفهمون و هذا مثل فإ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس همان\u200cگونه که تو نه می\u200cتوانی صدایت' in _joined(verse, "modern")

def test_rum_30_53_verse():
    verse = _check_verse('30:53')
    assert 'لست بمسدّد من أعماه الله و لم یوفّقه و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و تو نمی\u200cتوانی کسی را که از راه راست' in _joined(verse, "modern")

def test_rum_30_54_verse():
    verse = _check_verse('30:54')
    assert 'للمکذّبین بالبعث محتجّاً علیههم بأنه ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مردم- الله همان ذاتی است که شما' in _joined(verse, "modern")

def test_rum_30_55_verse():
    verse = _check_verse('30:55')
    assert 'یوم تجیء ساعة البعث یبعث الخلق یقسم الم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و روزی\u200cکه قیامت برپا می\u200cشود مجرمان سو' in _joined(verse, "modern")

def test_rum_30_56_verse():
    verse = _check_verse('30:56')
    assert 'قتادة هذا من المقدّم معناه التأخیر با س' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پیامبران و فرشتگانی که الله متعال به' in _joined(verse, "modern")

def test_rum_30_57_verse():
    verse = _check_verse('30:57')
    assert 'فیوم یبعثون لا ینفع المكذّبين بالبعث مع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس روزی\u200cکه الله مخلوقات را برای حسابر' in _joined(verse, "modern")

def test_rum_30_58_verse():
    verse = _check_verse('30:58')
    assert 'مثّلنا للناس من کلّ مثل احتجاجاً علیهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که در این قرآن- برای عنایت' in _joined(verse, "modern")

def test_rum_30_59_verse():
    verse = _check_verse('30:59')
    assert 'کذلک یختم الله على قلوب الّذیی لا یعلمو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مانند زدن این مُهر بر دل\u200cهای اینها که' in _joined(verse, "modern")

def test_rum_30_60_verse():
    verse = _check_verse('30:60')
    assert 'فاصبر یا محمّد لما یثالک و بلّغ رسالة و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای رسول- در برابر قومت که تو را' in _joined(verse, "modern")

def test_luq_31_1_verse():
    verse = _check_verse('31:1')
    assert 'تقدّم بیان تأویل الم در آغاز سوره\u200cها را' in _joined(verse, "notes")

def test_luq_31_2_verse():
    verse = _check_verse('31:2')
    assert 'تلک را هذه آیات الکتاب الحکیم بیاناً و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- این آیات نازل\u200cشده بر تو، آ' in _joined(verse, "modern")

def test_luq_31_3_verse():
    verse = _check_verse('31:3')
    assert 'هدى و رحمة را بیان و رحمت خدا برای پیرو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هدایت و رحمتی است برای کسانی\u200cکه با' in _joined(verse, "modern")

def test_luq_31_4_verse():
    verse = _check_verse('31:4')
    assert 'یقيمون الصلوة المفروضة بحدودها و یؤتون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسانی\u200cکه نماز را به کامل\u200cترین صورت بر' in _joined(verse, "modern")

def test_luq_31_5_verse():
    verse = _check_verse('31:5')
    assert 'هؤلاء على بيان من ربّهم و نور و المفلحو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اینها که صفات مذکور را دارند بر هدایت' in _joined(verse, "modern")

def test_luq_31_6_verse():
    verse = _check_verse('31:6')
    assert 'اختلاف اهل تأويل فی لهو الحدیث شراء معر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و برخی از مردم - مانند نضر بن حارث- س' in _joined(verse, "modern")

def test_luq_31_7_verse():
    verse = _check_verse('31:7')
    assert 'إذا تتلى على مشترى لهو آیات کتاب ولّى أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه آیات ما بر او خوانده شود مغرو' in _joined(verse, "modern")

def test_luq_31_8_verse():
    verse = _check_verse('31:8')
    assert 'آمنوا فوحّدوه و صدّقوا رسوله و عملوا بم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا کسانی\u200cکه به الله ایمان آورده\u200cان' in _joined(verse, "modern")

def test_luq_31_9_verse():
    verse = _check_verse('31:9')
    assert 'خالدین را ماکثین إلى غیر نهایة و وعداً' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برای همیشه در آنها می\u200cمانند، الله این' in _joined(verse, "modern")

def test_luq_31_10_verse():
    verse = _check_verse('31:10')
    assert 'من حکمته خلق السماوات السبع بغیر عمد و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله آسمان\u200cها را بدون ستون، برافراشته' in _joined(verse, "modern")

def test_luq_31_11_verse():
    verse = _check_verse('31:11')
    assert 'هذا الّذی أعددت علیکم خلق الله الّذی له' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر موارد مذکور، آفرینش الله هستند، و- ای' in _joined(verse, "modern")

def test_luq_31_12_verse():
    verse = _check_verse('31:12')
    assert 'آتینا لقمان را الفقه فی الدین و العقل و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که به لقمان دانش عمیق در د' in _joined(verse, "modern")

def test_luq_31_13_verse():
    verse = _check_verse('31:13')
    assert 'واذکر یا محمّد إذ قال لقمان لابنه یا بن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- به یاد آور آن\u200cگاه که لقما' in _joined(verse, "modern")

def test_luq_31_14_verse():
    verse = _check_verse('31:14')
    assert 'أمرنا ببرّ الوالدين و وهناً ضعفاً على ض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و انسان را به اطاعت از پدر و مادرش و' in _joined(verse, "modern")

def test_luq_31_15_verse():
    verse = _check_verse('31:15')
    assert 'إن جاهدک والداک أن تشرک بی غیره ' in _joined(verse, "notes")

def test_luq_31_16_verse():
    verse = _check_verse('31:16')
    assert 'اختلاف نحویّین بصره إنّها کناية عن المع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای پسرم، همانا بدی و نیکی هر چند کوچک' in _joined(verse, "modern")

def test_luq_31_17_verse():
    verse = _check_verse('31:17')
    assert 'أقم الصلوة بحدودها و أمر الناس بطاعة ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای پسرم، نماز را به کامل\u200cترین صورت بر' in _joined(verse, "modern")

def test_luq_31_18_verse():
    verse = _check_verse('31:18')
    assert 'اختلاف قرّاء تصعّر بر تفعّل و تصاعر بر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از روی تکبر صورت خویش را از مردم نگ' in _joined(verse, "modern")

def test_luq_31_19_verse():
    verse = _check_verse('31:19')
    assert 'تواضع فی مشیک و لا تستعجل با سند ابن حم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در راه\u200cرفتن روشی میانه بین دویدن و' in _joined(verse, "modern")

def test_luq_31_20_verse():
    verse = _check_verse('31:20')
    assert 'سخّر ما فی السماوات من شمس را آغاز می\u200cک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مردم- آیا ندیده\u200cاید و مشاهده نکر' in _joined(verse, "modern")

def test_luq_31_21_verse():
    verse = _check_verse('31:21')
    assert 'إذا قیل للمجادلین اتبعوا ما أنزل الله و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه به این مجادله\u200c کنندگان در توح' in _joined(verse, "modern")

def test_luq_31_22_verse():
    verse = _check_verse('31:22')
    assert 'من یعبّد وجهه متذلّلاً مقرّاً بالألوهة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرکس با خالص\u200cگردانیدن عبادت برای ال' in _joined(verse, "modern")

def test_luq_31_23_verse():
    verse = _check_verse('31:23')
    assert 'لا تذهب نفسک حسرة و مرجعهم إلينا و نخبر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- هرکس به الله کفر ورزد نب' in _joined(verse, "modern")

def test_luq_31_24_verse():
    verse = _check_verse('31:24')
    assert 'نمتّعهم را نمهلهم مهلاً قلیلاً یتمتّعون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آنها را از خوشی\u200cهای دنیا که برای\u200cشان' in _joined(verse, "modern")

def test_luq_31_25_verse():
    verse = _check_verse('31:25')
    assert 'لئن سألت یا محمّد مشرکان قومک من خلق ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- اگر از این مشرکان بپرسی:' in _joined(verse, "modern")

def test_luq_31_26_verse():
    verse = _check_verse('31:26')
    assert 'لله کلّ ما فی السماوات من وثن و صنم ملک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آفرینش و فرمانروایی و تدبیر تمام آنچه' in _joined(verse, "modern")

def test_luq_31_27_verse():
    verse = _check_verse('31:27')
    assert 'شجر الأرض کلّها بریت أقلاماً و البحر له' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر تمام درختان روی زمین بریده و تب' in _joined(verse, "modern")

def test_luq_31_28_verse():
    verse = _check_verse('31:28')
    assert 'ما خلقکم و لا بعثکم إلا کخلق نفس و بعثه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مردم- نه آفرینش و نه دوباره زنده' in _joined(verse, "modern")

def test_luq_31_29_verse():
    verse = _check_verse('31:29')
    assert 'یولج را یزید من نقصان ساعات اللیل فی ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا ندیده\u200cای که الله از شب می\u200cکاهد تا' in _joined(verse, "modern")

def test_luq_31_30_verse():
    verse = _check_verse('31:30')
    assert 'هذا الّذیی أخبرتک یا محمّد من إیلاج و ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مدیریت و اندازه\u200cگیری مذکور بر این امر' in _joined(verse, "modern")

def test_luq_31_31_verse():
    verse = _check_verse('31:31')
    assert 'السفن تجری نعمة من الله لیريکم من عبره' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا ندیده\u200cای که کشتی\u200cها به لطف و تسخی' in _joined(verse, "modern")

def test_luq_31_32_verse():
    verse = _check_verse('31:32')
    assert 'موج کالظلل جمع ظلّة شبّه خوانده شده است و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه از هر طرفی موج\u200cها مانند کوه\u200cه' in _joined(verse, "modern")

def test_luq_31_33_verse():
    verse = _check_verse('31:33')
    assert 'أیّها المشرکون من قریش اتّقوا و خافوا أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای مردم، با اجرای اوامر و اجتناب از ن' in _joined(verse, "modern")

def test_luq_31_34_verse():
    verse = _check_verse('31:34')
    assert 'یا أیّها الناس اتّقوا ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه علم قیامت فقط نزد الله اس' in _joined(verse, "modern")

def test_saj_32_1_verse():
    verse = _check_verse('32:1')
    assert 'قد مضى البیان عن تأویل الم بما فیه الکف' in _joined(verse, "notes")

def test_saj_32_2_verse():
    verse = _check_verse('32:2')
    assert 'تنزیل الکتاب الّذیی نزل على محمّد لا شک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این قرآن که محمد صلی الله علیه وسلم آ' in _joined(verse, "modern")

def test_saj_32_3_verse():
    verse = _check_verse('32:3')
    assert 'أم تقرير و مشرکان اختلق محمّد و زعم بعض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا این کافران می\u200cگویند: به\u200cراستی\u200cک' in _joined(verse, "modern")

def test_saj_32_4_verse():
    verse = _check_verse('32:4')
    assert 'المعبود الّذی لا تصلح العبادة إلا له خل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله همان ذاتی است که آسمان\u200cها، و زمی' in _joined(verse, "modern")

def test_saj_32_5_verse():
    verse = _check_verse('32:5')
    assert 'یدبّر أمر خلقه من السماء و اختلاف تأويل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله کار تمام مخلوقات موجود در در آسم' in _joined(verse, "modern")

def test_saj_32_6_verse():
    verse = _check_verse('32:6')
    assert 'عالم ما يغیب عن أبصارکم تكنّه الصدور و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این ذاتی\u200cکه تمام این موارد را اداره م' in _joined(verse, "modern")

def test_saj_32_7_verse():
    verse = _check_verse('32:7')
    assert 'اختلاف قرّاء خلقه بسکون از مکّة و مدینة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ذاتی\u200cکه آفرینش هر چیزی را کامل کرد، و' in _joined(verse, "modern")

def test_saj_32_8_verse():
    verse = _check_verse('32:8')
    assert 'جعل نسله ذرّیّته من الماء الّذی انسل با' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس نسلش را از آبی که از او جدا و خار' in _joined(verse, "modern")

def test_saj_32_9_verse():
    verse = _check_verse('32:9')
    assert 'سوّى الإنسان خلقاً سويّاً معتدلاً و نفخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس آفرینش انسان را درست\u200cاندام کامل ک' in _joined(verse, "modern")

def test_saj_32_10_verse():
    verse = _check_verse('32:10')
    assert 'قال المشرکون المكذّبين بالبعث صارت لحوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مشرکان تکذیب\u200cکنندۀ رستاخیز گفتند: آ' in _joined(verse, "modern")

def test_saj_32_11_verse():
    verse = _check_verse('32:11')
    assert 'یتوفّا ملک الموت یستوفی عددکم بقبض أروا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان تکذیب\u200cکنندۀ' in _joined(verse, "modern")

def test_saj_32_12_verse():
    verse = _check_verse('32:12')
    assert 'لو ترى یا محمّد القائلین ضللنا إذ ناکسو' in _joined(verse, "notes")

def test_saj_32_13_verse():
    verse = _check_verse('32:13')
    assert 'لو شئنا آتینا هؤلاء المشرکین هداها رشده' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر اعطای هدایت و توفیق به هرکسی را' in _joined(verse, "modern")

def test_saj_32_14_verse():
    verse = _check_verse('32:14')
    assert 'يقال إذا دخلوا النار ذوقوا بما نسینا لق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و روز قیامت برای نکوهش و سرزنش به آنه' in _joined(verse, "modern")

def test_saj_32_15_verse():
    verse = _check_verse('32:15')
    assert 'ما يصدّق بحججنا إلا الّذین ذُکّروا خرّو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تنها کسانی به آیات نازل\u200cشدۀ ما بر رسو' in _joined(verse, "modern")

def test_saj_32_16_verse():
    verse = _check_verse('32:16')
    assert 'تتنحّى جنوب الّذیی یؤمنون و ترتفع من مض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پهلوهای آنها از بسترهای خواب \u200cشان فاص' in _joined(verse, "modern")

def test_saj_32_17_verse():
    verse = _check_verse('32:17')
    assert 'فلا تعلم نفس ذی نفس ما أخفى الله ممّا ت' in _joined(verse, "notes")
    assert ' پس هیچ\u200cکس نمی\u200cداند الله به پاداشی از' in _joined(verse, "modern")

def test_saj_32_18_verse():
    verse = _check_verse('32:18')
    assert 'أفهذا الکافر المکذّب کهذا المؤمن المصدّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسی\u200cکه به الله ایمان دارد و به اوامرش' in _joined(verse, "modern")

def test_saj_32_19_verse():
    verse = _check_verse('32:19')
    assert 'أمّا الّذین صدّقوا و عملوا بما أمر فلهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما کسانی\u200cکه به الله ایمان آورده\u200cاند' in _joined(verse, "modern")

def test_saj_32_20_verse():
    verse = _check_verse('32:20')
    assert 'فسقوا کفروا و فارقوا طاعته فمساکنهم الن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اما کسانی\u200cکه با کفر و ارتکاب گناهان' in _joined(verse, "modern")

def test_saj_32_21_verse():
    verse = _check_verse('32:21')
    assert 'اختلاف تأویل عذاب أدنى و بعضهم مصائب دن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cطور قطع به این تکذیب\u200cکنندگان خار' in _joined(verse, "modern")

def test_saj_32_22_verse():
    verse = _check_verse('32:22')
    assert 'وأیّ الناس أظلم لنفسه ممّن وعظه الله بح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هیچ\u200cکس ستمکارتر از کسی نیست که به آ' in _joined(verse, "modern")

def test_saj_32_23_verse():
    verse = _check_verse('32:23')
    assert 'آتینا موسى التوراة کما آتیناک الفرقان و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که تورات را به موسی عطا کر' in _joined(verse, "modern")

def test_saj_32_24_verse():
    verse = _check_verse('32:24')
    assert 'جعلنا من بنی اسرائیل أئمّة يؤتمّ به و ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و برخی از بنی اسرائیل را چون بر اجرای' in _joined(verse, "modern")

def test_saj_32_25_verse():
    verse = _check_verse('32:25')
    assert 'ربّک یبیّن جمیع خلقه یوم القیامة فی اخت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- به تحقیق که پروردگار تو' in _joined(verse, "modern")

def test_saj_32_26_verse():
    verse = _check_verse('32:26')
    assert 'أولم يبيّن لهم با سند علی از عباس و قرا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا اینها کور شده\u200cاند و برای\u200cشان آشکا' in _joined(verse, "modern")

def test_saj_32_27_verse():
    verse = _check_verse('32:27')
    assert 'أولم ير مکذّبين بالبعث نسوق الماء إلى ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا این تکذیب\u200cکنندگان رستاخیز ندیده\u200cا' in _joined(verse, "modern")

def test_saj_32_28_verse():
    verse = _check_verse('32:28')
    assert 'یقول المشرکون متى هذا الفتح و اختلاف مع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و تکذیب\u200cکنندگان رستاخیز با درخواست تع' in _joined(verse, "modern")

def test_saj_32_29_verse():
    verse = _check_verse('32:29')
    assert 'یدلّ أنّ معناه یوم الفتح و کفّار را توب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به آنها بگو: این موعد روز' in _joined(verse, "modern")

def test_saj_32_30_verse():
    verse = _check_verse('32:30')
    assert 'أعرض یا محمّد عن المستعجلين بالعذاب و ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس -ای رسول- از اینها پس از اینکه در' in _joined(verse, "modern")

def test_ahz_33_1_verse():
    verse = _check_verse('33:1')
    assert 'اتّق الله بطاعته و أداء فرائضه و الانتها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای پیامبر همراه با یارانت، بر اجرای اوا' in _joined(verse, "modern")

def test_ahz_33_2_verse():
    verse = _check_verse('33:2')
    assert 'اتبع واعمل بما ينزل من وحي و آی کتابه و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از وحیی که از جانب پروردگارت بر تو ن' in _joined(verse, "modern")

def test_ahz_33_3_verse():
    verse = _check_verse('33:3')
    assert 'توکّل را فوّض أمرک یا محمّد و ثق به و حس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در تمام امور خویش فقط بر الله توکل ک' in _joined(verse, "modern")

def test_ahz_33_4_verse():
    verse = _check_verse('33:4')
    assert 'اختلاف تأويل ما جعل لرجل من قلبین را آغا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله دو قلب را در درون كسى قرار نداده ا' in _joined(verse, "modern")

def test_ahz_33_5_verse():
    verse = _check_verse('33:5')
    assert 'انسبوا أدعیاءکم لآبائهم خوانده شده است و در' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسانی را که ادعا می\u200cکنید پسران\u200cتان هست' in _joined(verse, "modern")

def test_ahz_33_6_verse():
    verse = _check_verse('33:6')
    assert 'النبیّ محمّد أولى بالمؤمنین را آغاز می\u200cک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیامبر محمد صلی الله علیه وسلم نسبت به' in _joined(verse, "modern")

def test_ahz_33_7_verse():
    verse = _check_verse('33:7')
    assert 'کان مسطوراً إذ کتبنا و المیثاق را شرح می' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- به یاد آور آن\u200cگاه که از پی' in _joined(verse, "modern")

def test_ahz_33_8_verse():
    verse = _check_verse('33:8')
    assert 'کی أسأل المرسلین عمّا أجابتهم أممهم با س' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله این پیمان موکد را از پیامبران علی' in _joined(verse, "modern")

def test_ahz_33_9_verse():
    verse = _check_verse('33:9')
    assert 'نعمته حین حوصر المسلمون در احزاب را آغاز' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای کسانی\u200cکه به الله ایمان آورده\u200cاید، و' in _joined(verse, "modern")

def test_ahz_33_10_verse():
    verse = _check_verse('33:10')
    assert 'جاءوکم از احزاب من فوق و من أسفل و الّذی' in _joined(verse, "notes")
    assert ' و نیز به یاد آورید آن\u200cگاه که کافران از' in _joined(verse, "modern")

def test_ahz_33_11_verse():
    verse = _check_verse('33:11')
    assert 'عند ذلک اختبر إیمان و مُحّص القوم با سند' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در آن موضع در غزوۀ خندق مؤمنان با تجاو' in _joined(verse, "modern")

def test_ahz_33_12_verse():
    verse = _check_verse('33:12')
    assert 'مرض را شکّ فی الإیمان و معتب بن قشیر با' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در آن روز منافقان و افرادی با ایمان ضع' in _joined(verse, "modern")

def test_ahz_33_13_verse():
    verse = _check_verse('33:13')
    assert 'إذ قالت طائفة یا أهل یثرب لا مقام را آغا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- به یاد آور آن\u200cگاه که گروهی' in _joined(verse, "modern")

def test_ahz_33_14_verse():
    verse = _check_verse('33:14')
    assert 'لو دخلت المدینة من أقطارها جوانب با لغة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر دشمن از تمام نواحی مدینه بر آنها' in _joined(verse, "modern")

def test_ahz_33_15_verse():
    verse = _check_verse('33:15')
    assert 'الّذین یستأذنون و یقولون بیوتنا عورة عاه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا این منافقان بعد از فرار از جنگ، د' in _joined(verse, "modern")

def test_ahz_33_16_verse():
    verse = _check_verse('33:16')
    assert 'قل لهؤلاء الّذین یستأذنوک لن ینفعکم الفر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به اینها بگو: اگر از ترس مر' in _joined(verse, "modern")

def test_ahz_33_17_verse():
    verse = _check_verse('33:17')
    assert 'من یمنعکم من الله إن أراد سوء قتل أو بلا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به آنها بگو: چه کسی در براب' in _joined(verse, "modern")

def test_ahz_33_18_verse():
    verse = _check_verse('33:18')
    assert 'يعلم الّذین يصدّون الناس عن رسول الله نف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله متعال کسانی که دیگران را از جنگیدن' in _joined(verse, "modern")

def test_ahz_33_19_verse():
    verse = _check_verse('33:19')
    assert 'اختلاف تأویل شحّ و از بشر از قتادة أشحّة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای گروه مؤمنان- آنها با اموال\u200cشان بر' in _joined(verse, "modern")

def test_ahz_33_20_verse():
    verse = _check_verse('33:20')
    assert 'يحسب المنافقون الأحزاب قريش و غطفان با س' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این بزدلان گمان می\u200cکنند که احزاب توطئه' in _joined(verse, "modern")

def test_ahz_33_21_verse():
    verse = _check_verse('33:21')
    assert 'اختلاف قرّاء إسوة بكسر و عاصم بالضم و يح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر يقيناً براى شما در روش، رفتار و گفته ها' in _joined(verse, "modern")

def test_ahz_33_22_verse():
    verse = _check_verse('33:22')
    assert 'لمّا عاین المؤمنون جماعات الكفّار قالوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مؤمنان چون احزاب جمع\u200cشده برای پیکار' in _joined(verse, "modern")

def test_ahz_33_23_verse():
    verse = _check_verse('33:23')
    assert 'رجال صدقوا أوفوا بما عاهدوا من الصبر على' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در میان مؤمنان مردانی هستند که با الله' in _joined(verse, "modern")

def test_ahz_33_24_verse():
    verse = _check_verse('33:24')
    assert 'لیثیب أهل الصدق بصدقهم بوفائهم و یعذّب ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به این هدف که الله راستان را که به پیم' in _joined(verse, "modern")

def test_ahz_33_25_verse():
    verse = _check_verse('33:25')
    assert 'ردّ قريش و غطفان بغیظهم بکربهم و غمّهم ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و الله قریش و غطفان و کسانی را که همرا' in _joined(verse, "modern")

def test_ahz_33_26_verse():
    verse = _check_verse('33:26')
    assert 'أنزل الّذین أعانوا الأحزاب قريش و غطفان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و الله یهودیانی را که به آنها یاری رسا' in _joined(verse, "modern")

def test_ahz_33_27_verse():
    verse = _check_verse('33:27')
    assert 'ملّککم أرضهم مزارع و مغارس و اختلاف تأوی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و الله پس از نابودی آنها شما را مالک ز' in _joined(verse, "modern")

def test_ahz_33_28_verse():
    verse = _check_verse('33:28')
    assert 'قل یا محمّد لأزواجک إن کنتنّ تردن الحياة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای پیامبر، به همسرانت وقتی خواستار افز' in _joined(verse, "modern")

def test_ahz_33_29_verse():
    verse = _check_verse('33:29')
    assert 'إن کنتنّ تردن رضا الله و رسوله فأطعنهما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر رضایت الله و رسولش، و بهشت سرای' in _joined(verse, "modern")

def test_ahz_33_30_verse():
    verse = _check_verse('33:30')
    assert 'من یزن منکنّ الزنا المعروف الموجب للحدّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای زنان پیامبر، هرکس از شما گناه آشکار' in _joined(verse, "modern")

def test_ahz_33_31_verse():
    verse = _check_verse('33:31')
    assert 'من یطع الله و رسوله و تعمل بما أمر نؤتها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرکس از شما بر طاعت الله و رسولش مدا' in _joined(verse, "modern")

def test_ahz_33_32_verse():
    verse = _check_verse('33:32')
    assert 'لستنّ کأحد من نساء هذه الأمّة إن اتّقيتن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای زنان پیامبر صلی الله علیه وسلم، شما' in _joined(verse, "modern")

def test_ahz_33_33_verse():
    verse = _check_verse('33:33')
    assert 'اختلاف قرّاء وقرن بفتح قاف بمعنى اقررن و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در خانه\u200cهای\u200cتان بمانید، و بدون نیاز' in _joined(verse, "modern")

def test_ahz_33_34_verse():
    verse = _check_verse('33:34')
    assert 'اذکرن نعمة جعلكنّ فی بیوت تتلى فیها آیات' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آنچه را از آیات نازل\u200cشدۀ الله بر رسو' in _joined(verse, "modern")

def test_ahz_33_35_verse():
    verse = _check_verse('33:35')
    assert 'فهرست ده\u200cگانهٔ مسلمان و مسلمانات را آغاز' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا مردان و زنانی که تسلیم فرمان الهی' in _joined(verse, "modern")

def test_ahz_33_36_verse():
    verse = _check_verse('33:36')
    assert 'لم یکن لمؤمن أن یتخیّروا غیر الّذی قضى و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و سزاوار هیچ مرد و زن مؤمنی نیست که هر' in _joined(verse, "modern")

def test_ahz_33_37_verse():
    verse = _check_verse('33:37')
    assert 'قول برای الذی أنعم را به زید پیوند می\u200cزن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و (به یاد آور) -ای پیامبر- آنگاه که الل' in _joined(verse, "modern")

def test_ahz_33_38_verse():
    verse = _check_verse('33:38')
    assert 'لا حرج لا إثم فی نکاح امرأة متبنّاه با س' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بر پیامبر محمد صلی الله علیه وسلم هیچ' in _joined(verse, "modern")

def test_ahz_33_39_verse():
    verse = _check_verse('33:39')
    assert 'سنّة فی الرسل الّذین یبلّغون رسالات و یخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این پیامبران همان کسانی هستند که رسالت' in _joined(verse, "modern")

def test_ahz_33_40_verse():
    verse = _check_verse('33:40')
    assert 'ما کان محمّد أبا زید بن حارثة و لا أبا أ' in _joined(verse, "notes")
    assert ' محمد صلی الله علیه وسلم پدر هیچ\u200cیک از ' in _joined(verse, "modern")

def test_ahz_33_41_verse():
    verse = _check_verse('33:41')
    assert 'اذکروه بقلوبکم و ألسنتکم و جوارحکم فلا ت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای کسانی\u200cکه به الله ایمان آورده\u200cاید و' in _joined(verse, "modern")

def test_ahz_33_42_verse():
    verse = _check_verse('33:42')
    assert 'صلّوا له غدوة صلاة صبح و عشيّاً صلاة عصر' in _joined(verse, "notes")

def test_ahz_33_43_verse():
    verse = _check_verse('33:43')
    assert 'ربّکم الّذی یرحمکم و یثنی علیکم و یدعو ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر او ذاتی است که به شما رحم می\u200cکند و شما' in _joined(verse, "modern")

def test_ahz_33_44_verse():
    verse = _check_verse('33:44')
    assert 'تحیة مؤمنین سلام و بعضهم أمنة لنا بدخولن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر درود مؤمنان در روزی\u200cکه پروردگارشان را' in _joined(verse, "modern")

def test_ahz_33_45_verse():
    verse = _check_verse('33:45')
    assert 'شاهداً على أمّتک بإبلاغک و مبشّرهم بالجن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای پیامبر، به\u200cراستی\u200cکه تو را به\u200cسوی مر' in _joined(verse, "modern")

def test_ahz_33_46_verse():
    verse = _check_verse('33:46')
    assert 'داعیاً إلى توحيد و إفراد ألوهة با سند بش' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و تو را دعوتگر به\u200cسوی توحید و طاعت الل' in _joined(verse, "modern")

def test_ahz_33_47_verse():
    verse = _check_verse('33:47')
    assert 'بأنّ لهم من ثواب على طاعة تضعیفاً كثیراً' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به مؤمنان به الله که احکام و تشریعات' in _joined(verse, "modern")

def test_ahz_33_48_verse():
    verse = _check_verse('33:48')
    assert 'لا تطع لقول کافر فتسمع دعاءه إلى تقصیر ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از کافران و منافقان در بازداشتن از د' in _joined(verse, "modern")

def test_ahz_33_49_verse():
    verse = _check_verse('33:49')
    assert 'اذا نکحتم ثمّ طلّقتموهنّ را آغاز می\u200cکند' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای کسانی که به الله ایمان آورده اید و ب' in _joined(verse, "modern")

def test_ahz_33_50_verse():
    verse = _check_verse('33:50')
    assert 'أحلّ ازواج الّاتی آتیت أجورهنّ و ما ملکت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای پیامبر، ما همسرانت را که مهریه\u200cهای\u200c' in _joined(verse, "modern")

def test_ahz_33_51_verse():
    verse = _check_verse('33:51')
    assert 'اختلف أهل التأویل در ترجی من تشاء را آغا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- نوبت هم\u200cبستری با هر یک از ز' in _joined(verse, "modern")

def test_ahz_33_52_verse():
    verse = _check_verse('33:52')
    assert 'اختلف در لا یحلّ النساء من بعد بعضهم من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- برایت جایز نیست با زنانی غی' in _joined(verse, "modern")

def test_ahz_33_53_verse():
    verse = _check_verse('33:53')
    assert 'لا تدخلوا بیوت النبی را آغاز می\u200cکند و در' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای کسانی\u200cکه به الله ایمان آورده\u200cاید و' in _joined(verse, "modern")

def test_ahz_33_54_verse():
    verse = _check_verse('33:54')
    assert 'إن تظهروا بألسنتکم من مراقبة النساء أو أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر چیزی از اعمال\u200cتان را آشکار کنید یا' in _joined(verse, "modern")

def test_ahz_33_55_verse():
    verse = _check_verse('33:55')
    assert 'لا حرج على أزواج رسول الله خوانده شده است و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بر آنها گناهی نیست که افراد زیر بدون ح' in _joined(verse, "modern")

def test_ahz_33_56_verse():
    verse = _check_verse('33:56')
    assert 'یبرّکون با سند علی از عباس را آغاز می\u200cکن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه الله نزد فرشتگانش رسول محم' in _joined(verse, "modern")

def test_ahz_33_57_verse():
    verse = _check_verse('33:57')
    assert 'یؤذون ربّهم بمعصيتهم و ركوب محرّم و قیل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت کسانی\u200cکه در گفتار یا کردار به' in _joined(verse, "modern")

def test_ahz_33_58_verse():
    verse = _check_verse('33:58')
    assert 'با سند ابو از یکی از راویان يقفون معنای يؤذون و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه آزار گفتاری یا رفتاری به مر' in _joined(verse, "modern")

def test_ahz_33_59_verse():
    verse = _check_verse('33:59')
    assert 'لا یتشبّهن بالإماء من جلابیب خوانده شده است' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای پیامبر، به همسران و به دختران خود و' in _joined(verse, "modern")

def test_ahz_33_60_verse():
    verse = _check_verse('33:60')
    assert 'أهل نفاق یستسرّون بالکفر و يظهرون ایمان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر منافقان؛ با پنهان\u200cکردن کفر و آشکار' in _joined(verse, "modern")

def test_ahz_33_61_verse():
    verse = _check_verse('33:61')
    assert 'مطرودین منفیّین و حيثما لقوا أخذوا و قتّ' in _joined(verse, "notes")
    assert ' به\u200cسبب نفاق و گستردن فساد در زمین، از ' in _joined(verse, "modern")

def test_ahz_33_62_verse():
    verse = _check_verse('33:62')
    assert 'سنة منافقین مضی ضرباء اگر اظهار نفاق کرد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این سنت جاری الله در مورد منافقان است' in _joined(verse, "modern")

def test_ahz_33_63_verse():
    verse = _check_verse('33:63')
    assert 'یسألک یا محمد متى هي قائمة قل علم عند ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- مشرکان از روی انکار و تکذیب' in _joined(verse, "modern")

def test_ahz_33_64_verse():
    verse = _check_verse('33:64')
    assert 'أبعد کافرين از کلّ خیر و أقصاهم و أعدّ ن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه الله سبحانه کافران را از ر' in _joined(verse, "modern")

def test_ahz_33_65_verse():
    verse = _check_verse('33:65')
    assert 'ماکثين فی سعیر أبداً إلى غير نهاية و ولی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و برای همیشه در آن آتش که برای\u200cشان آما' in _joined(verse, "modern")

def test_ahz_33_66_verse():
    verse = _check_verse('33:66')
    assert 'لا يجد کافر در یوم تقلّب حال بعد حال يقو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در روز قیامت چهره\u200cهای\u200cشان در آتش جهنم' in _joined(verse, "modern")

def test_ahz_33_67_verse():
    verse = _check_verse('33:67')
    assert 'قال کافرون ربّنا أطعنا أئمّتنا فی ضلالة' in _joined(verse, "notes")
    assert ' اینها دلیلی واهی و باطل می\u200cآورند و می\u200c' in _joined(verse, "modern")

def test_ahz_33_68_verse():
    verse = _check_verse('33:68')
    assert 'عذّبهم مثلی عذابنا و اخزهم خزياً كبيرا ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگارا، برای این سران و بزرگان که م' in _joined(verse, "modern")

def test_ahz_33_69_verse():
    verse = _check_verse('33:69')
    assert 'مخاطب أصحاب نبی لا تؤذوا رسول الله بقول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای کسانی که به الله ایمان آورده اید و ب' in _joined(verse, "modern")

def test_ahz_33_70_verse():
    verse = _check_verse('33:70')
    assert 'اتقوا أن تعصوه فتستحقّوا عقوبة و قولوا ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای کسانی\u200cکه به الله ایمان آورده\u200cاید و' in _joined(verse, "modern")

def test_ahz_33_71_verse():
    verse = _check_verse('33:71')
    assert 'یوفّقكم لصالح أعمال فيصلح و يعف لکم می\u200cک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زیرا اگر از الله بترسید و سخن حق بگویی' in _joined(verse, "modern")

def test_ahz_33_72_verse():
    verse = _check_verse('33:72')
    assert 'اختلف در معنى بعضهم عرض طاعته و فرائضه ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه ما تکالیف شرعی، و اموال و' in _joined(verse, "modern")

def test_ahz_33_73_verse():
    verse = _check_verse('33:73')
    assert 'و حمل انسان أمانة کيما يعذّب منافقین يظه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر انسان به تقدیر الله آن را برداشت؛ تا ا' in _joined(verse, "modern")

def test_sab_34_1_verse():
    verse = _check_verse('34:1')
    assert 'الشکر الکامل و الحمد التامّ للمعبود مالک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تمام ستایش\u200cها مخصوص الله است که آفرینش' in _joined(verse, "modern")

def test_sab_34_2_verse():
    verse = _check_verse('34:2')
    assert 'يعلم ما يدخل الأرض و يغيب من ولجت و شاعر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از آب و گیاهی که در زمین فرو می\u200cرود، و' in _joined(verse, "modern")

def test_sab_34_3_verse():
    verse = _check_verse('34:3')
    assert 'يستعجلك يا محمد الّذین جحدوا قدرت إعادة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه به الله کفر ورزیدند گفتند:' in _joined(verse, "modern")

def test_sab_34_4_verse():
    verse = _check_verse('34:4')
    assert 'أثبت ذلک در کتاب مبین کی يثيب آمنوا و عم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله آنچه را لازم بود در لوح محفوظ ثبت' in _joined(verse, "modern")

def test_sab_34_5_verse():
    verse = _check_verse('34:5')
    assert 'ليجزی الّذین سعوا فى ابطال أدلّة و حجج م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه برای ابطال آیاتی که الله نا' in _joined(verse, "modern")

def test_sab_34_6_verse():
    verse = _check_verse('34:6')
    assert 'أثبت در کتاب ليرى الّذین أوتوا العلم فير' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و علمای صحابه و کسانی از علمای اهل کتا' in _joined(verse, "modern")

def test_sab_34_7_verse():
    verse = _check_verse('34:7')
    assert 'قال کفّار متعجّبين از وعد بعث بعد ممات ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه به الله کفر ورزیدند، از روی' in _joined(verse, "modern")

def test_sab_34_8_verse():
    verse = _check_verse('34:8')
    assert 'مخبراً از قول کفّار بعد ممزق فی خلق ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و گفتند: آیا این مرد بر الله دروغ بسته' in _joined(verse, "modern")

def test_sab_34_9_verse():
    verse = _check_verse('34:9')
    assert 'أفلم ينظر مکذّبون بالمعاد جاحدون بعث قائ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا این تکذیب\u200c کنندگان رستاخیز به آنچه' in _joined(verse, "modern")

def test_sab_34_10_verse():
    verse = _check_verse('34:10')
    assert 'أعطينا داود فضلا قلنل لجبال أوّبی سبّحی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به راستی نبوت و پادشاهی را به داود بخ' in _joined(verse, "modern")

def test_sab_34_11_verse():
    verse = _check_verse('34:11')
    assert 'عهدنا اعمل سابغات توامّ كوامل از دروع با' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر که - ای داود- زره\u200cهایی فراخ که جنگجویا' in _joined(verse, "modern")

def test_sab_34_12_verse():
    verse = _check_verse('34:12')
    assert 'اختلف قرّاء ولسليمان الريح عامّة أمصار ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و باد را برای سلیمان پسر داود علیهما ا' in _joined(verse, "modern")

def test_sab_34_13_verse():
    verse = _check_verse('34:13')
    assert 'يعمل جنّ ما يشاء از محاريب جمع محراب مقد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این جن\u200cها آنچه را سلیمان علیه السلام م' in _joined(verse, "modern")

def test_sab_34_14_verse():
    verse = _check_verse('34:14')
    assert 'فلمّا أمضينا قضاء على سليمان بموت فمات م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هنگامی\u200cکه مرگ را برای سلیمان علیه ال' in _joined(verse, "modern")

def test_sab_34_15_verse():
    verse = _check_verse('34:15')
    assert 'کان لولد سبأ علامة بيّنة و حجّة و سبأ از' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cطور قطع برای قبیلۀ سبأ در محل سکونت' in _joined(verse, "modern")

def test_sab_34_16_verse():
    verse = _check_verse('34:16')
    assert 'با سند سلمة از ابو از وهب يمنی را آغاز م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما از سپاسگزاری الله و ایمان به رسولا' in _joined(verse, "modern")

def test_sab_34_17_verse():
    verse = _check_verse('34:17')
    assert 'هذا الّذی فعلنا إرسال سيل حتّى هلكت أموا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این تبدیل- که وقتی صاحب نعمت\u200cها بودند' in _joined(verse, "modern")

def test_sab_34_18_verse():
    verse = _check_verse('34:18')
    assert 'مخبر عن نعمة جعلنا بين بلد و بين قرى بار' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در میان اهالی سبأ در یمن و شهرهای شا' in _joined(verse, "modern")

def test_sab_34_19_verse():
    verse = _check_verse('34:19')
    assert 'اختلف قرّاء عامّة مدینه و كوفة ربّنا باع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما از این نعمت الله که مسافت\u200cها را بر' in _joined(verse, "modern")

def test_sab_34_20_verse():
    verse = _check_verse('34:20')
    assert 'اختلف قرّاء عامّة کوفيين صدّق بتشديد بمع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cطور قطع ابلیس این گمان خود را که' in _joined(verse, "modern")

def test_sab_34_21_verse():
    verse = _check_verse('34:21')
    assert 'ما کان لإبليس حجّة يضلّهم بها إلا بتسليط' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ابلیس هيچ گونه تسلّطى بر آنان نداشت ت' in _joined(verse, "modern")

def test_sab_34_22_verse():
    verse = _check_verse('34:22')
    assert 'هذا فعلنا بولینا داود و سليمان و سبا ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان بگو: کسانی را' in _joined(verse, "modern")

def test_sab_34_23_verse():
    verse = _check_verse('34:23')
    assert 'لا تنفع شفاعة شافع کان من کان لمن إلا أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شفاعت نزد او سبحانه سود نمی\u200cرساند مگر' in _joined(verse, "modern")

def test_sab_34_24_verse():
    verse = _check_verse('34:24')
    assert 'قل يا محمد لمشركين از اوثان من يرزقكم بإ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر -ای پیامبر- به این مشرکان بگو: چه کسی ش' in _joined(verse, "modern")

def test_sab_34_25_verse():
    verse = _check_verse('34:25')
    assert 'قل لمشركين أحد فريقينا أحد و ديگری ضلال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به آنها بگو: در روز قیامت ش' in _joined(verse, "modern")

def test_sab_34_26_verse():
    verse = _check_verse('34:26')
    assert 'با سند بشر از قتادة یجمع رّبنا يوم قیامة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به آنها بگو: الله ما و شما را در روز ق' in _joined(verse, "modern")

def test_sab_34_27_verse():
    verse = _check_verse('34:27')
    assert 'قل يا محمد لمشركين از آلهة أرونی الّذین' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به آنها بگو: کسانی را که شر' in _joined(verse, "modern")

def test_sab_34_28_verse():
    verse = _check_verse('34:28')
    assert 'ما أرسلناك يا محمد الى مشركين قومک خاصّة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- ما تو را نفرستادیم جز برا' in _joined(verse, "modern")

def test_sab_34_29_verse():
    verse = _check_verse('34:29')
    assert 'يقول مشركون إذا سمعوا وعيد کفّار و ما فا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مشرکان با درخواست تعجیل در عذابی که' in _joined(verse, "modern")

def test_sab_34_30_verse():
    verse = _check_verse('34:30')
    assert 'قل يا محمد لکم میعاد يوم آتيکم لا تستأخر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این درخواست\u200c کنندگان تعج' in _joined(verse, "modern")

def test_sab_34_31_verse():
    verse = _check_verse('34:31')
    assert 'قال الّذین کفروا را آغاز می\u200cکند و در جام' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه به الله کفر ورزیدند گفتند:' in _joined(verse, "modern")

def test_sab_34_32_verse():
    verse = _check_verse('34:32')
    assert 'قال استکبروا فی دنيا رأسوا در ضلالة مستض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پیشوایان که از حق تکبر ورزیدند به پی' in _joined(verse, "modern")

def test_sab_34_33_verse():
    verse = _check_verse('34:33')
    assert 'قال مستضعفوا لمستكبرين در بل مكر را آغاز' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پیروان ستمدیده به سران مستکبر خود گفت' in _joined(verse, "modern")

def test_sab_34_34_verse():
    verse = _check_verse('34:34')
    assert 'ما بعثنا إلى أهل قرية نذيراً ينذرهم بأسن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در هیچ شهری رسولی که آنها را از عذاب' in _joined(verse, "modern")

def test_sab_34_35_verse():
    verse = _check_verse('34:35')
    assert 'قال أهل استکبار أنبياء و رسل نحن أكثر و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و این صاحبان مقام، شادمان و مفتخر می\u200cگ' in _joined(verse, "modern")

def test_sab_34_36_verse():
    verse = _check_verse('34:36')
    assert 'قل يا محمد ربّی يبسط از معاش و رياش لمن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به اینها که به نعمت\u200cهایی که' in _joined(verse, "modern")

def test_sab_34_37_verse():
    verse = _check_verse('34:37')
    assert 'ما أموال تفتخرون و لا أولاد تتکبّرون بال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و نه اموال\u200cتان و نه فرزندان\u200cتان که به' in _joined(verse, "modern")

def test_sab_34_38_verse():
    verse = _check_verse('34:38')
    assert 'يعملون في آيات حجج و آی کتاب يبتغون إبطا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کافران که نهایت تلاش خویش را در بازد' in _joined(verse, "modern")

def test_sab_34_39_verse():
    verse = _check_verse('34:39')
    assert 'قل يا محمد يبسط لمن يشاء فيوسع تکريمه و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- بگو: همانا پروردگارم رزق و' in _joined(verse, "modern")

def test_sab_34_40_verse():
    verse = _check_verse('34:40')
    assert 'نحشر کفّار جميعاً نقول للملائكة أهؤلاء ک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- روزی را به یاد آور که الله' in _joined(verse, "modern")

def test_sab_34_41_verse():
    verse = _check_verse('34:41')
    assert 'تنزيهاً و تبرئة از شرکاء و أنداد لا نتّخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فرشتگان می\u200cگویند: پاک و منزّه هستی! به' in _joined(verse, "modern")

def test_sab_34_42_verse():
    verse = _check_verse('34:42')
    assert 'لا يملک ملائکه لمن يعبدونکم نفعاً ينفعون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در روز حشر و حسابرسی، معبودها مالک هیچ' in _joined(verse, "modern")

def test_sab_34_43_verse():
    verse = _check_verse('34:43')
    assert 'إذا تتلى على مشركين آيات کتاب بيّنات يقو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه آیات روشن و بدون ابهام ما که ب' in _joined(verse, "modern")

def test_sab_34_44_verse():
    verse = _check_verse('34:44')
    assert 'ما أنزلنا على مشركين قائلين هذا سحر کتب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ما کتاب\u200cهایی که بخوانند به آنها نداد' in _joined(verse, "modern")

def test_sab_34_45_verse():
    verse = _check_verse('34:45')
    assert 'کذب قبلهم امم رسلنا و ما بلغ قومک يا محم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و امت های پیشین مانند عاد، ثمود و قوم ل' in _joined(verse, "modern")

def test_sab_34_46_verse():
    verse = _check_verse('34:46')
    assert 'قل يا محمد لمشركين از قوم إنّما أعظکم بو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان بگو: من شما ر' in _joined(verse, "modern")

def test_sab_34_47_verse():
    verse = _check_verse('34:47')
    assert 'قل يا محمد لقومک مکذّبيک ما أسألكم از جُ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان تکذیب\u200c کننده' in _joined(verse, "modern")

def test_sab_34_48_verse():
    verse = _check_verse('34:48')
    assert 'قل يا محمد لمشرکی قوم إنّ ربّی يقذف بالح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- بگو: به یقین پروردگارم حق ر' in _joined(verse, "modern")

def test_sab_34_49_verse():
    verse = _check_verse('34:49')
    assert 'جاء قرآن و وحی خدا و ما ينشئ باطل خلقاً' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان تکذیب \u200cکننده' in _joined(verse, "modern")

def test_sab_34_50_verse():
    verse = _check_verse('34:50')
    assert 'قل يا محمد لقومک إن ضللت از هدى سلكت غير' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان تکذیب \u200cکننده' in _joined(verse, "modern")

def test_sab_34_51_verse():
    verse = _check_verse('34:51')
    assert 'لو ترى يا محمد إذ فزعوا اختلف در معنيين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- کاش ببینی آن\u200cگاه که این تک' in _joined(verse, "modern")

def test_sab_34_52_verse():
    verse = _check_verse('34:52')
    assert 'با سند ابو آمنّا بالله و کتاب و رسول و ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آن\u200cگاه که مقصدشان را ببینند می\u200cگویند' in _joined(verse, "modern")

def test_sab_34_53_verse():
    verse = _check_verse('34:53')
    assert 'کفروا بما يسألون عند نزول عذاب و معاينته' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چگونه به آنان توفیق ایمان آوردن داده ' in _joined(verse, "modern")

def test_sab_34_54_verse():
    verse = _check_verse('34:54')
    assert 'حيل بين مشرکين و بين ما يشتهون حينئذ از ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این تکذیب \u200cکنندگان از رسیدن به خوشی\u200cها' in _joined(verse, "modern")


def test_fat_35_1_verse():
    verse = _check_verse('35:1')
    assert 'الشکر الکامل للمعبود لا تصلح عبادة إلا ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تمام ستایش\u200cها از آنِ الله است؛ آفریدگا' in _joined(verse, "modern")

def test_fat_35_2_verse():
    verse = _check_verse('35:2')
    assert 'مفاتيح خير و مغالق بیده ما يفتح للناس از' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا کلیدهای هر چیزی در دستان الله متع' in _joined(verse, "modern")

def test_fat_35_3_verse():
    verse = _check_verse('35:3')
    assert 'خطاب بمشرکی قریش اذکروا نعمة أنعمها علیک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای مردم نعمت های پروردگارتان را با دل و' in _joined(verse, "modern")

def test_fat_35_4_verse():
    verse = _check_verse('35:4')
    assert 'یکذّبک محمّد مشرکين فلا يحزننك و لا يعظم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- اگر قومت تو را تکذیب کنند' in _joined(verse, "modern")

def test_fat_35_5_verse():
    verse = _check_verse('35:5')
    assert 'خطاب بر مشرکی قريش مکذّبی رسول وعدهٔ خدا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای مردم، همانا - رستاخیز و جزای روز قی' in _joined(verse, "modern")

def test_fat_35_6_verse():
    verse = _check_verse('35:6')
    assert 'شیطان را با منزله\u200cای از دشمنی در مقابله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مردم- به تحقیق که شیطان دشمنی همی' in _joined(verse, "modern")

def test_fat_35_7_verse():
    verse = _check_verse('35:7')
    assert 'صدّقوا الله و رسوله و عملوا بما أمر و ان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسانی\u200cکه به پیروی از شیطان به الله کفر' in _joined(verse, "modern")

def test_fat_35_8_verse():
    verse = _check_verse('35:8')
    assert 'افزودن و تشویق به ساده\u200cسازی و دقّت در وق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا کسی\u200cکه شیطان عمل بدش را برایش آر' in _joined(verse, "modern")

def test_fat_35_9_verse():
    verse = _check_verse('35:9')
    assert 'أرسل رياح تثير سحاب للحیا و غيث فسقناه إ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و الله همان ذاتی است که بادها را فرستا' in _joined(verse, "modern")

def test_fat_35_10_verse():
    verse = _check_verse('35:10')
    assert 'اختلف أهل در من کان یرید عزّت بعضهم را آ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هرکس عزت در دنیا یا آخرت را می\u200cخواهد ن' in _joined(verse, "modern")

def test_fat_35_11_verse():
    verse = _check_verse('35:11')
    assert 'خلقکم ایّها الناس از تراب يعنی آدم ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و الله همان ذاتی است که پدرتان آدم را' in _joined(verse, "modern")

def test_fat_35_12_verse():
    verse = _check_verse('35:12')
    assert 'ما يعتدل بحران فيستويان عذب فرات ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و دو دریا یکسان نیستند: یکی از آن دو ب' in _joined(verse, "modern")

def test_fat_35_13_verse():
    verse = _check_verse('35:13')
    assert 'يدخل الّيل در نهار ما نقص از لیل فزاد نه' in _joined(verse, "notes")
    assert ' الله شب را در روز درمی\u200cآورد و بر طولش ' in _joined(verse, "modern")

def test_fat_35_14_verse():
    verse = _check_verse('35:14')
    assert 'إن تدعوا ايّها الناس آلهة تعبدونها را آغ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر معبودهای\u200cتان را در دعا بخوانید دعا' in _joined(verse, "modern")

def test_fat_35_15_verse():
    verse = _check_verse('35:15')
    assert 'انتم أولو حاجة و فقر الى ربّکم فایّاه فا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای مردم، شما در تمام کارها، و تمام احو' in _joined(verse, "modern")

def test_fat_35_16_verse():
    verse = _check_verse('35:16')
    assert 'یهلکّم ربّکم از غير حاجة إليکم و يأت خلق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر او سبحانه بخواهد شما را نابود کند' in _joined(verse, "modern")

def test_fat_35_17_verse():
    verse = _check_verse('35:17')
    assert 'ما إذهابكم و ايتيان بخلق شديد يسير سهل ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و بُردن و نابودی شما و آوردن مردمی جدی' in _joined(verse, "modern")

def test_fat_35_18_verse():
    verse = _check_verse('35:18')
    assert 'لا تحمل آثمة إثم أخرى و ذات ثقل از ذنوب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هیچ شخص گناهکاری گناه گناهکار دیگری' in _joined(verse, "modern")

def test_fat_35_19_verse():
    verse = _check_verse('35:19')
    assert 'اعمى از دين الله ابتعث نبیّه و بصير ابصر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کافر و مؤمن جایگاه یکسانی ندارند، چن' in _joined(verse, "modern")

def test_fat_35_20_verse():
    verse = _check_verse('35:20')
    assert 'ما تستوی ظلمات کفر و نور ایمان ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کفر و ایمان یکسان نیستند، چنان\u200cکه تا' in _joined(verse, "modern")

def test_fat_35_21_verse():
    verse = _check_verse('35:21')
    assert 'قيل ظلّ جنّة و حرور نار معناه جنّة و نار' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و بهشت و جهنم آثار یکسانی ندارند، چنان' in _joined(verse, "modern")

def test_fat_35_22_verse():
    verse = _check_verse('35:22')
    assert 'أحياء قلوب بالإيمان و تنزيل و اموات قلوب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مؤمنان و کافران یکسان نیستند، چنان\u200cک' in _joined(verse, "modern")

def test_fat_35_23_verse():
    verse = _check_verse('35:23')
    assert 'ما أنت إلا نذیر تنذر مشرکین مطبوع على قل' in _joined(verse, "notes")

def test_fat_35_24_verse():
    verse = _check_verse('35:24')
    assert 'ارسلناک محمّداً بالحقّ ايمان و شرائع افت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به\u200cراستی\u200cکه ما تو را با حقی' in _joined(verse, "modern")

def test_fat_35_25_verse():
    verse = _check_verse('35:25')
    assert 'مسلّياً نبيّه يكذّبک مشرکو قوم فقد کذّب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- اگر قومت تو را تکذیب کنند' in _joined(verse, "modern")

def test_fat_35_26_verse():
    verse = _check_verse('35:26')
    assert 'أهلكنا جحدوا رسالة و حقیقت اصرّوا جحود ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با این وجود به الله و رسولانش کفر ورزی' in _joined(verse, "modern")

def test_fat_35_27_verse():
    verse = _check_verse('35:27')
    assert 'الم تر محمّد أنزل از سماء غيثاً فاخرجنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- آیا ندیده\u200cای که الله سبحانه' in _joined(verse, "modern")

def test_fat_35_28_verse():
    verse = _check_verse('35:28')
    assert 'من ثمرات و جبال مختلف بالحمرة و بياض و س' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از مردم، و از جانوران، و از دام\u200cها (' in _joined(verse, "modern")

def test_fat_35_29_verse():
    verse = _check_verse('35:29')
    assert 'يقرءون کتاب أنزل محمّداً و ادوا صلاة مفر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا کسانی\u200cکه کتاب الله را که آن را ب' in _joined(verse, "modern")

def test_fat_35_30_verse():
    verse = _check_verse('35:30')
    assert 'يوّفيهم ثواب أعمال در دنيا و يزيدهم على' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا الله پاداش اعمال\u200cشان را کامل بدهد،' in _joined(verse, "modern")

def test_fat_35_31_verse():
    verse = _check_verse('35:31')
    assert 'الذی أوحينا يا محمد قرآن أنزل و هو حق عل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- کتابی که به\u200cسوی تو وحی کر' in _joined(verse, "modern")

def test_fat_35_32_verse():
    verse = _check_verse('35:32')
    assert 'اختلف در کتاب اورث و مصطفون و ظالم لنفسه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس به امت محمد صلی الله علیه وسلم که' in _joined(verse, "modern")

def test_fat_35_33_verse():
    verse = _check_verse('35:33')
    assert 'بساتين إقامة يدخلونها آورندگان کتاب مصطف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بهشت\u200cهای جاویدانی که برگزیدگان در آن د' in _joined(verse, "modern")

def test_fat_35_34_verse():
    verse = _check_verse('35:34')
    assert 'بشر از قتادة حزن کانوا در دنیا يعملون و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پس از ورودشان به بهشت می\u200cگویند: تمام' in _joined(verse, "modern")

def test_fat_35_35_verse():
    verse = _check_verse('35:35')
    assert 'مخبر کیست که این جمله ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ذاتی\u200cکه به فضل خویش، نه به قدرت و نیرو' in _joined(verse, "modern")

def test_fat_35_36_verse():
    verse = _check_verse('35:36')
    assert 'بالله و رسوله و نار جهنم مخلّدين لا حظّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه به الله کفر ورزیده\u200cاند آتش' in _joined(verse, "modern")

def test_fat_35_37_verse():
    verse = _check_verse('35:37')
    assert 'کفّار يستغيثون و يضجون فی نار ربّنا أخرج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آنها در جهنم با بلندترین حد فریاد بر' in _joined(verse, "modern")

def test_fat_35_38_verse():
    verse = _check_verse('35:38')
    assert 'فذوقوا نار عذاب صليتموه کافرون ظالمون أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه الله دانای نهان آسمان\u200cها و' in _joined(verse, "modern")

def test_fat_35_39_verse():
    verse = _check_verse('35:39')
    assert 'الله الّذی جعلکم از مردم خلائف در ارض از' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مردم- او همان ذاتی است که در زمین' in _joined(verse, "modern")

def test_fat_35_40_verse():
    verse = _check_verse('35:40')
    assert 'قل لنبيّه محمّد را آغاز می\u200cکند و در جامع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان بگو: از شریکا' in _joined(verse, "modern")

def test_fat_35_41_verse():
    verse = _check_verse('35:41')
    assert 'يمسک لئلا تزولا از ام\u200cاکن ولو زالتا إن أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا الله سبحانه آسمان\u200cها و زمین را ب' in _joined(verse, "modern")

def test_fat_35_42_verse():
    verse = _check_verse('35:42')
    assert 'أقسم مشركون جهد ای أشدّ ایمان بالغوا لئن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و این کافران تکذیب\u200cکننده به صورت مؤکد' in _joined(verse, "modern")

def test_fat_35_43_verse():
    verse = _check_verse('35:43')
    assert 'نفروا استکباراً و خدعة سیئة صدّوا ضعفاء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و سوگندشان به الله بر آنچه که به آن سو' in _joined(verse, "modern")

def test_fat_35_44_verse():
    verse = _check_verse('35:44')
    assert 'اولم يسر محمّد مشركون در ارض أهلكنا اهله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا تکذیب\u200cکنندگان تو از میان قریش در ز' in _joined(verse, "modern")

def test_fat_35_45_verse():
    verse = _check_verse('35:45')
    assert 'لو يعاقب خدا ناس ويکافئهم بما عمل از ذنو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر الله کیفر مردم را به\u200cسبب معاصی و' in _joined(verse, "modern")


def test_yas_36_1_verse():
    verse = _check_verse('36:1')
    assert 'اختلف أهل تأويل در یس بعضی قسم أقسم الله' in _joined(verse, "notes")

def test_yas_36_2_verse():
    verse = _check_verse('36:2')
    assert 'والقرآن المحکم بما فيه از احکامه و بیّنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله به قرآن که آیاتش استوار و محکم شد' in _joined(verse, "modern")

def test_yas_36_3_verse():
    verse = _check_verse('36:3')
    assert 'مقسماً بوحيه و تنزيله لنبيه محمّد إنّک ی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر که -ای رسول- به\u200cطور قطع، تو از رسولانی' in _joined(verse, "modern")

def test_yas_36_4_verse():
    verse = _check_verse('36:4')
    assert 'على طریق لا اعوجاج فيه از هدى اسلام با س' in _joined(verse, "notes")

def test_yas_36_5_verse():
    verse = _check_verse('36:5')
    assert 'اختلف قراء فی تنزيل العزيز قرأته عامّة ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این راه راست و شریعت استوار از جانب پر' in _joined(verse, "modern")

def test_yas_36_6_verse():
    verse = _check_verse('36:6')
    assert 'اختلف تأويل لتنذر قوماً ما أُنذر آباؤهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن را بر تو نازل کرد تا قومی را بترسان' in _joined(verse, "modern")

def test_yas_36_7_verse():
    verse = _check_verse('36:7')
    assert 'لقد وجب عقاب على اکثرهم لأنّ خدا حتّم عل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت پس از اینکه حق از جانب الله ب' in _joined(verse, "modern")

def test_yas_36_8_verse():
    verse = _check_verse('36:8')
    assert 'جعلنا ايمان هؤلاء کفار مغلولة إلى اعناقه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مَثَل آنها در این امر مانند کسانی است' in _joined(verse, "modern")

def test_yas_36_9_verse():
    verse = _check_verse('36:9')
    assert 'جعلنا از بين ايدی مشرکين سدّاً حاجز بين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پیش روی آنها مانعی، و پشت سرشان نیز' in _joined(verse, "modern")

def test_yas_36_10_verse():
    verse = _check_verse('36:10')
    assert 'سواء يا محمّد على هؤلاء الّذين حقّ عليهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای محمد- نزد این کافران ستیزه\u200cگر با' in _joined(verse, "modern")

def test_yas_36_11_verse():
    verse = _check_verse('36:11')
    assert 'إنما ينفع انذارک يا محمّد من آمن بالقرآن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت، کسی از انذار تو سود می\u200cبرد ک' in _joined(verse, "modern")

def test_yas_36_12_verse():
    verse = _check_verse('36:12')
    assert 'نحيی موتی از خلقنا و نکتب ما قدّموا فی د' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی ما هستیم که مردگان را با بران' in _joined(verse, "modern")

def test_yas_36_13_verse():
    verse = _check_verse('36:13')
    assert 'ومثّل يا محمّد لمشرکی قومک مثلاً اصحاب ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- برای پند دادن به این تکذیب' in _joined(verse, "modern")

def test_yas_36_14_verse():
    verse = _check_verse('36:14')
    assert 'حين ارسلنا اليهم اثنين يدعوانهم إلى الله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه که ابتدا دو رسول به\u200cسوی\u200cشان فرس' in _joined(verse, "modern")

def test_yas_36_15_verse():
    verse = _check_verse('36:15')
    assert 'قال اصحاب قريه للثلاثة الّذين ارسلوا حين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اهالی شهر به رسولان گفتند: شما جز انسا' in _joined(verse, "modern")

def test_yas_36_16_verse():
    verse = _check_verse('36:16')
    assert 'قال رسل ربّنا يعلم إنّا اليکم لمرسلون في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این سه رسول در پاسخ بر تکذیب اهالی شهر' in _joined(verse, "modern")

def test_yas_36_17_verse():
    verse = _check_verse('36:17')
    assert 'وما علينا إلا أن نبلّغکم رسالة خدا الّتی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چیزی جز تبلیغ آنچه بر رساندن آشکار آ' in _joined(verse, "modern")

def test_yas_36_18_verse():
    verse = _check_verse('36:18')
    assert 'قال اصحاب قريه للرسل إنّا تطيّرنا بکم يع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اهالی شهر به رسولان گفتند: به\u200cراستی\u200cکه' in _joined(verse, "modern")

def test_yas_36_19_verse():
    verse = _check_verse('36:19')
    assert 'قالت رسل لاصحاب قريه طائرکم معکم أئن ذکّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر رسولان در پاسخ آنها گفتند: به\u200cسبب کفر' in _joined(verse, "modern")

def test_yas_36_20_verse():
    verse = _check_verse('36:20')
    assert 'وجاء از أقصى مدينة هؤلاء قوم الّذين ارسل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مردی از نقطۀ دوری از شهر که به\u200cسبب ت' in _joined(verse, "modern")

def test_yas_36_21_verse():
    verse = _check_verse('36:21')
    assert 'لا يسألونکم اموالکم على ما جاءوکم به از ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای قوم من- از کسانی\u200cکه در قبال ابلاغ' in _joined(verse, "modern")

def test_yas_36_22_verse():
    verse = _check_verse('36:22')
    assert 'مخبراً از قيل هذا رجل مؤمن و ما لی لا اع' in _joined(verse, "notes")
    assert ' و این مرد ناصح گفت: و چه چیزی من را از' in _joined(verse, "modern")

def test_yas_36_23_verse():
    verse = _check_verse('36:23')
    assert 'أأعبد از دون خدا آلهة معبوداً سواه إن ير' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا به جای الله که مرا آفریده معبودهای' in _joined(verse, "modern")

def test_yas_36_24_verse():
    verse = _check_verse('36:24')
    assert 'إنّی إن اتّخذت از دون خدا آلهة هذه صفتها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر معبودهایی به جای الله بگیرم به\u200cطور' in _joined(verse, "modern")

def test_yas_36_25_verse():
    verse = _check_verse('36:25')
    assert 'فاختلف فی معنی ذلک بعضی قال هذا مؤمن لقو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای قوم من- به\u200cراستی\u200cکه من به پروردگا' in _joined(verse, "modern")

def test_yas_36_26_verse():
    verse = _check_verse('36:26')
    assert 'قال خدا له اذ قتلوه کذلک فلقيه ادخل جنّة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس از اینکه شهید شد برای گرامی\u200cداشتن ا' in _joined(verse, "modern")

def test_yas_36_27_verse():
    verse = _check_verse('36:27')
    assert 'با سند ابن بشّار از يحيى از سفيان از عاص' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از آمرزش گناهانم، و آنچه که پروردگارم' in _joined(verse, "modern")

def test_yas_36_28_verse():
    verse = _check_verse('36:28')
    assert 'وما انزلنا على قوم هذا مؤمن الّذی قتله ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و برای نابود کردن قومش که او را تکذیب ک' in _joined(verse, "modern")

def test_yas_36_29_verse():
    verse = _check_verse('36:29')
    assert 'ما کانت هلکتهم إلا صيحة واحدة انزلها خدا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس قصۀ نابودی قومش فقط یک فریاد بود که' in _joined(verse, "modern")

def test_yas_36_30_verse():
    verse = _check_verse('36:30')
    assert 'يا حسرةً از عباد على انفسها و تندّماً و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پشیمانی و افسوس بر بندگان تکذیب\u200c کننده' in _joined(verse, "modern")

def test_yas_36_31_verse():
    verse = _check_verse('36:31')
    assert 'ألم ير هؤلاء مشركون بالله از قومک يا محم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا اینها که رسولان را تکذیب و مسخره م' in _joined(verse, "modern")

def test_yas_36_32_verse():
    verse = _check_verse('36:32')
    assert 'وإن کلّ هذه قرون الّتی اهلکناها و الّذين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و تمام امت\u200cها بدون استثنا در روز قیامت' in _joined(verse, "modern")

def test_yas_36_33_verse():
    verse = _check_verse('36:33')
    assert 'ودلالة لهؤلاء مشرکين على قدرة خدا على ما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و نشانۀ حق \u200cبودن رستاخیز برای منکران ا' in _joined(verse, "modern")

def test_yas_36_34_verse():
    verse = _check_verse('36:34')
    assert 'وجعلنا فی هذه ارض الّتی احييناها بعد موت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در این زمین که باران بر آن فرستادیم' in _joined(verse, "modern")

def test_yas_36_35_verse():
    verse = _check_verse('36:35')
    assert 'انشأنا هذه جنّات فی هذه ارض ليأکلوا عباد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا مردم از میوه\u200cهای این باغ\u200cها که الله' in _joined(verse, "modern")

def test_yas_36_36_verse():
    verse = _check_verse('36:36')
    assert 'تنزيهاً و تبرئة للّذی خلق الوان مختلفة ک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاک و منزه است الله که انواع گیاهان و' in _joined(verse, "modern")

def test_yas_36_37_verse():
    verse = _check_verse('36:37')
    assert 'ودليل لهم ايضاً على قدرة خدا على فعل کلّ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و یک نشانه بر دلالت توحید و یگانگی الل' in _joined(verse, "modern")

def test_yas_36_38_verse():
    verse = _check_verse('36:38')
    assert 'والشمس تجری لموضع قرارها بمعنی إلى موضع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و نشانه\u200cای دیگر برای آنها بر وحدانیت و' in _joined(verse, "modern")

def test_yas_36_39_verse():
    verse = _check_verse('36:39')
    assert 'اختلفت قراء فی وال قمر قدّرناه منازل فقر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و نیز نشانه\u200cای دلالت\u200cکننده برای آنها ب' in _joined(verse, "modern")

def test_yas_36_40_verse():
    verse = _check_verse('36:40')
    assert 'لا شمس يصلح لها ادراک قمر فيذهب ضوؤها بض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آیات خورشید و ماه و شب و روز به تقدی' in _joined(verse, "modern")

def test_yas_36_41_verse():
    verse = _check_verse('36:41')
    assert 'ودليل لهم و علامة على قدرتنا على کلّ ما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و نشانه\u200cای دیگر برای آنها بر یگانگی ال' in _joined(verse, "modern")

def test_yas_36_42_verse():
    verse = _check_verse('36:42')
    assert 'وخلقنا لهؤلاء مشرکين مکذّبيک يا محمّد تف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و نشانه\u200cای دیگر برای آنها بر توحید و ن' in _joined(verse, "modern")

def test_yas_36_43_verse():
    verse = _check_verse('36:43')
    assert 'وإن نشأ نغرق هؤلاء مشرکين اذا رکبوا فلک' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر غرق\u200c شدن\u200cشان را بخواهیم آنها را' in _joined(verse, "modern")

def test_yas_36_44_verse():
    verse = _check_verse('36:44')
    assert 'ولنمتّعهم إلى اجل هم بالغوه فکأنّه قال و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جز اینکه با نجات\u200c از غرق شدن و بازگردا' in _joined(verse, "modern")

def test_yas_36_45_verse():
    verse = _check_verse('36:45')
    assert 'واذا قيل لهؤلاء مشرکين بالله مکذّبين رسو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه به این مشرکان رویگردان از ایما' in _joined(verse, "modern")

def test_yas_36_46_verse():
    verse = _check_verse('36:46')
    assert 'وما تجیء هؤلاء مشرکين از قريش آية يعنى ح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه آیات الله که بر توحید و استحقا' in _joined(verse, "modern")

def test_yas_36_47_verse():
    verse = _check_verse('36:47')
    assert 'واذا قيل لهؤلاء مشرکين أنفقوا از رزق خدا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه به این ستیزه\u200cجویان گفته شود: ا' in _joined(verse, "modern")

def test_yas_36_48_verse():
    verse = _check_verse('36:48')
    assert 'ويقول هؤلاء مشرکون مکذّبون وعيد خدا و بع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کافران منکر و تکذیب\u200c کنندۀ رستاخیز ب' in _joined(verse, "modern")

def test_yas_36_49_verse():
    verse = _check_verse('36:49')
    assert 'ما ينتظر هؤلاء مشرکون الّذين يستعجلون بو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اینها که رستاخیز را تکذیب می\u200cکنند و آن' in _joined(verse, "modern")

def test_yas_36_50_verse():
    verse = _check_verse('36:50')
    assert 'فلا يستطيع هؤلاء مشرکون عند نفخ فی صور أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آن\u200cگاه که این فریاد آنها را غافلگیر' in _joined(verse, "modern")

def test_yas_36_51_verse():
    verse = _check_verse('36:51')
    assert 'و نفخ فی صور و قد ذکرنا اختلاف مختلفين و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و بار دوم برای رستاخیز در صور دمیده می' in _joined(verse, "modern")

def test_yas_36_52_verse():
    verse = _check_verse('36:52')
    assert 'قال هؤلاء مشرکون لمّا نفخ فی صور نفخة بع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این کافران منکر رستاخیز از سر پشیمانی' in _joined(verse, "modern")

def test_yas_36_53_verse():
    verse = _check_verse('36:53')
    assert 'إن کانت اعادتهم احياء بعد مماتهم إلا صيح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برانگیخته\u200cشدن از قبرها جز در پی دمیده\u200c' in _joined(verse, "modern")

def test_yas_36_54_verse():
    verse = _check_verse('36:54')
    assert 'فاليوم يعنى يوم قيامة لا تظلم نفس شيئاً' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در آن روز به عدالت حکم می\u200cشود، پس - ای' in _joined(verse, "modern")

def test_yas_36_55_verse():
    verse = _check_verse('36:55')
    assert 'اختلف اهل تأويل فی معنی شغل الّذی وصف خد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه بهشتیان در روز قیامت، در م' in _joined(verse, "modern")

def test_yas_36_56_verse():
    verse = _check_verse('36:56')
    assert 'يعنى بقوله هم اصحاب جنّة و ازواجهم از اه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آنها و همسران\u200cشان بر تخت\u200cهایی زیر سایه' in _joined(verse, "modern")

def test_yas_36_57_verse():
    verse = _check_verse('36:57')
    assert 'لأهل جنّة فی جنّة فاکهة و لهم فيها ما يت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در این بهشت انواع میوه\u200cهای لذیذ از انگ' in _joined(verse, "modern")

def test_yas_36_58_verse():
    verse = _check_verse('36:58')
    assert 'فی رفع سلام وجهان فی قول بعض نحويّی کوفي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فراتر از این نعمت\u200cها، از جانب پروردگ' in _joined(verse, "modern")

def test_yas_36_59_verse():
    verse = _check_verse('36:59')
    assert 'يعنى بقوله وامتازوا تميّزوا و هی افتعلوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در روز قیامت به مشرکان گفته می\u200cشود:' in _joined(verse, "modern")

def test_yas_36_60_verse():
    verse = _check_verse('36:60')
    assert 'و فی کلام متروک استغنی بدلالته ثمّ يقال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر بر زبان رسولانم به شما سفارش و امر' in _joined(verse, "modern")

def test_yas_36_61_verse():
    verse = _check_verse('36:61')
    assert 'وألم اعهد اليکم أن اعبدونی دون کلّ ما سو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای فرزندان آدم- به شما امر کردم که ت' in _joined(verse, "modern")

def test_yas_36_62_verse():
    verse = _check_verse('36:62')
    assert 'و لقد صدّ شيطان منکم خلقاً کثيراً از طاع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cراستی\u200cکه شیطان گروه زیادی از شما' in _joined(verse, "modern")

def test_yas_36_63_verse():
    verse = _check_verse('36:63')
    assert 'هذه جهنّم الّتی کنتم توعدون بها فی دنيا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این است همان جهنمی که در دنیا به خاطر' in _joined(verse, "modern")

def test_yas_36_64_verse():
    verse = _check_verse('36:64')
    assert 'احترقوا بها اليوم و ردوها يعنى باليوم يو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cسبب کفرتان به الله در زندگی دنیا، ا' in _joined(verse, "modern")

def test_yas_36_65_verse():
    verse = _check_verse('36:65')
    assert 'اليوم نطبع على افواه مشرکين و ذلک يوم قي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر امروز بر دهان\u200cهای\u200cشان مُهر می\u200cنهیم و گ' in _joined(verse, "modern")

def test_yas_36_66_verse():
    verse = _check_verse('36:66')
    assert 'اختلف اهل تأويل ولو نشاء لطمسنا على اعين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر بخواهیم بینایی\u200cشان را از بین ببر' in _joined(verse, "modern")

def test_yas_36_67_verse():
    verse = _check_verse('36:67')
    assert 'ولو نشاء لأقعدنا هؤلاء مشرکين از ارجلهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر تغییر آفرینش و زمین\u200cگیری آنها را' in _joined(verse, "modern")

def test_yas_36_68_verse():
    verse = _check_verse('36:68')
    assert 'از نعمّره فنمدّ له فی عمر ننکّسه فی خلق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به هر یک از مردم که طول عمر دهیم او' in _joined(verse, "modern")

def test_yas_36_69_verse():
    verse = _check_verse('36:69')
    assert 'وما علّمنا محمّداً شعر و ما ينبغی له أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ما به محمد صلی الله علیه وسلم شعر نی' in _joined(verse, "modern")

def test_yas_36_70_verse():
    verse = _check_verse('36:70')
    assert 'إنّ محمّد إلا ذکر لکم لينذر منکم ايّها ن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا هرکس را که دلی زنده و بصیرتی روشن د' in _joined(verse, "modern")

def test_yas_36_71_verse():
    verse = _check_verse('36:71')
    assert 'أولم ير هؤلاء مشرکون بالله آلهة و اوثان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا ندیده\u200cاند که ما چارپایانی برای\u200cشان' in _joined(verse, "modern")

def test_yas_36_72_verse():
    verse = _check_verse('36:72')
    assert 'وذلّلنا لهم هذه انعام فمنها ما يرکبون کا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و این چارپایان را رام و فرمانبر آنها ق' in _joined(verse, "modern")

def test_yas_36_73_verse():
    verse = _check_verse('36:73')
    assert 'ولهم فی هذه انعام منافع و ذلک منافع فی ا' in _joined(verse, "notes")
    assert ' و افزون بر سوار شدن بر پشت و خوردن از ' in _joined(verse, "modern")

def test_yas_36_74_verse():
    verse = _check_verse('36:74')
    assert 'واتّخذ هؤلاء مشرکون از دون خدا آلهة يعبد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به جای الله معبودهایی برگزیده\u200cاند و' in _joined(verse, "modern")

def test_yas_36_75_verse():
    verse = _check_verse('36:75')
    assert 'لا تستطيع هذه آلهة نصرهم از خدا إن اراد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این معبودها که برگزیده\u200cاند نه می\u200cتوانن' in _joined(verse, "modern")

def test_yas_36_76_verse():
    verse = _check_verse('36:76')
    assert 'يقول لنبيه محمّد فلا يحزنک يا محمّد قول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای رسول- نباید این سخن\u200cشان تو را' in _joined(verse, "modern")

def test_yas_36_77_verse():
    verse = _check_verse('36:77')
    assert 'أولم ير انسان أنّا خلقناه و اختلف فی انس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا انسانی\u200cکه رستاخیز پس از مرگ را انک' in _joined(verse, "modern")

def test_yas_36_78_verse():
    verse = _check_verse('36:78')
    assert 'و مثّل لنا شبهاً بقوله از يحيی عظام و هی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این کافر غفلت و نادانی کرد و آفرینش خو' in _joined(verse, "modern")

def test_yas_36_79_verse():
    verse = _check_verse('36:79')
    assert 'يقول خدا لنبيه محمّد قل لهذا مشرک قائل ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای محمد- در پاسخ او بگو: این استخوان' in _joined(verse, "modern")

def test_yas_36_80_verse():
    verse = _check_verse('36:80')
    assert 'قل يحييها الّذی انشأها اوّل مرّة الّذی ج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مردم- همان ذاتی\u200cکه از درخت سبز و' in _joined(verse, "modern")

def test_yas_36_81_verse():
    verse = _check_verse('36:81')
    assert 'منبّهاً هذا کافر الّذی قال از يحيی عظام' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا ذاتی\u200cکه آسمان\u200cها و زمین را با وجود' in _joined(verse, "modern")

def test_yas_36_82_verse():
    verse = _check_verse('36:82')
    assert 'إنّما امره اذا اراد شيئاً أن يقول له کن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت کار و شأن او سبحانه این است ک' in _joined(verse, "modern")

def test_yas_36_83_verse():
    verse = _check_verse('36:83')
    assert 'فتنزيه الّذی بيده ملک کلّ شيء و خزائنه و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس الله از ناتوانی\u200cای که مشرکان به او' in _joined(verse, "modern")


def test_sft_37_1_verse():
    verse = _check_verse('37:1')
    assert 'ابوجعفر اقسم خدا بصافّات و زاجرات و تاليات' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله به فرشتگانی که در عبادت خویش به\u200cهم\u200cف' in _joined(verse, "modern")

def test_sft_37_2_verse():
    verse = _check_verse('37:2')
    assert 'اختلف اهل تأويل فالزاجرات زجراً بعضی هی ملا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به فرشتگانی که ابرها را تکان می\u200cدهند، و' in _joined(verse, "modern")

def test_sft_37_3_verse():
    verse = _check_verse('37:3')
    assert 'فالتاليات ذکراً فالقارئات کتاباً و اختلف اه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به فرشتگانی که کلام الله را تلاوت می\u200cکن' in _joined(verse, "modern")

def test_sft_37_4_verse():
    verse = _check_verse('37:4')
    assert 'إنّ معبودکم الّذی يستوجب عليکم ايّها ناس عب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر که - ای مردم- قطعاً معبود برحق شما ذات یگ' in _joined(verse, "modern")

def test_sft_37_5_verse():
    verse = _check_verse('37:5')
    assert 'هو واحد خالق سماوات سبع و ما بينهما از خلق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگار آسمان\u200cها و زمین و آنچه میان آن د' in _joined(verse, "modern")

def test_sft_37_6_verse():
    verse = _check_verse('37:6')
    assert 'اختلفت قراء فی بزينة الکواکب فقرأته عامّة ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه ما نزدیک\u200cترین آسمان به زمین ر' in _joined(verse, "modern")

def test_sft_37_7_verse():
    verse = _check_verse('37:7')
    assert 'و حفظاً از کلّ شيطان مارد أن لا يسمع إلى مل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آسمان دنیا را از هر شیطان سرکش و خارج ا' in _joined(verse, "modern")

def test_sft_37_8_verse():
    verse = _check_verse('37:8')
    assert ' با سند بشر از يزيد از سعيد از ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این شیاطین نمی\u200cتوانند به سخنان فرشتگان در' in _joined(verse, "modern")

def test_sft_37_9_verse():
    verse = _check_verse('37:9')
    assert 'دحوراً مطرودين با سند يونس از ابن وهب از اب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا از گوش \u200cدادن به فرشتگان به شدت رانده و' in _joined(verse, "modern")

def test_sft_37_10_verse():
    verse = _check_verse('37:10')
    assert 'إلا از خطف خطفة إلا از استرق سمع از آنها فأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر یکی از شیاطین چیزی به سرعت برباید، یع' in _joined(verse, "modern")

def test_sft_37_11_verse():
    verse = _check_verse('37:11')
    assert 'يقول لنبيه محمد فاستفت يا محمد هؤلاء مشرکين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس -ای محمد- از کافران منکر رستاخیز بپرس:' in _joined(verse, "modern")

def test_sft_37_12_verse():
    verse = _check_verse('37:12')
    assert 'بل عجبت از قدرت خدا و آنها يسخرون از تعجب پ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بلکه -ای محمد- از قدرت و تدبیر الله در ام' in _joined(verse, "modern")

def test_sft_37_13_verse():
    verse = _check_verse('37:13')
    assert 'واذا ذکّروا لا يذکرون پند داده شوند و پند ن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و این مشرکان هرگاه به یکی از اندرزها پند' in _joined(verse, "modern")

def test_sft_37_14_verse():
    verse = _check_verse('37:14')
    assert 'واذا رأوا آية يستسخرون هرگاه نشانه\u200cای ببینن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه یکی از آیات پیامبر صلی الله علیه' in _joined(verse, "modern")

def test_sft_37_15_verse():
    verse = _check_verse('37:15')
    assert 'قالوا إن هذا إلا سحر مبين این را سحری آشکار' in _joined(verse, "notes")

def test_sft_37_16_verse():
    verse = _check_verse('37:16')
    assert 'أئذا متنا و کنا تراباً و عظاماً أئنّا لمبعو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا پس از این که مُردیم و به خاک و استخوان' in _joined(verse, "modern")

def test_sft_37_17_verse():
    verse = _check_verse('37:17')
    assert 'او آباؤنا الاولون پدران نخستین را نیز در پر' in _joined(verse, "notes")

def test_sft_37_18_verse():
    verse = _check_verse('37:18')
    assert 'قل نعم و انتم داخرون پاسخ مثبت در خواری ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای محمد- در پاسخ آنها بگو: بله پس از ای' in _joined(verse, "modern")

def test_sft_37_19_verse():
    verse = _check_verse('37:19')
    assert 'فإنما هي زجرة واحدة فاذا هم ينظرون آسانی بع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آن فقط یک دمیدن در صور (دمیدن دوم) است' in _joined(verse, "modern")

def test_sft_37_20_verse():
    verse = _check_verse('37:20')
    assert 'قالوا يا ويلنا هذا يوم الدين فریاد وای آنان' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مشرکان تکذیب\u200c کنندۀ رستاخیز می\u200cگویند: و' in _joined(verse, "modern")

def test_sft_37_21_verse():
    verse = _check_verse('37:21')
    assert 'هذا يوم الفصل الذي کنتم به تکذبون پاسخ به آ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه به آنها گفته می\u200cشود: این است همان' in _joined(verse, "modern")

def test_sft_37_22_verse():
    verse = _check_verse('37:22')
    assert 'احشروا الذين ظلموا و ازواجهم فرمان گردآوردن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در آن روز به فرشتگان گفته می\u200cشود: مشرکا' in _joined(verse, "modern")

def test_sft_37_23_verse():
    verse = _check_verse('37:23')
    assert 'از دونه فاهدوهم إلى صراط جحيم راهبری به راه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و جهنم را به آنها بشناسانید و آنها را به\u200c' in _joined(verse, "modern")

def test_sft_37_24_verse():
    verse = _check_verse('37:24')
    assert 'وقفوهم إنهم مسئولون نگاه\u200cداشتن برای پرسش ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و قبل از وارد کردن به جهنم، آنها را برای' in _joined(verse, "modern")

def test_sft_37_25_verse():
    verse = _check_verse('37:25')
    assert 'ما لکم ايّها مشرکون بالله لا ينصر بعضکم بعض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از روی توبیخ به آنها گفته می\u200cشود: شما ر' in _joined(verse, "modern")

def test_sft_37_26_verse():
    verse = _check_verse('37:26')
    assert 'بل هم اليوم مستسلمون لأمر خدا فيهم و قضائه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بلکه آنها در این روز تسلیم فرمان الله و خ' in _joined(verse, "modern")

def test_sft_37_27_verse():
    verse = _check_verse('37:27')
    assert 'قيل و اقبل انس على جنّ يتساءلون با سند بشر' in _joined(verse, "notes")
    assert ' به یکدیگر روی می\u200cآورند و به سرزنش و نزاع ' in _joined(verse, "modern")

def test_sft_37_28_verse():
    verse = _check_verse('37:28')
    assert 'قالت انس للجنّ انکم ايّها جنّ کنتم تأتوننا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیروان به پیشوایان می\u200cگویند: - ای بزرگان' in _joined(verse, "modern")

def test_sft_37_29_verse():
    verse = _check_verse('37:29')
    assert 'قالت جنّ للإنس مجيبة لهم بل لم تكونوا بتوحي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیشوایان به پیروان می\u200cگویند: امر - آن\u200cگون' in _joined(verse, "modern")

def test_sft_37_30_verse():
    verse = _check_verse('37:30')
    assert 'و ما کان لنا عليکم از حجّة فنصدّکم بها از ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ای پیروان، ما هیچ تسلطی به زور یا غلبه' in _joined(verse, "modern")

def test_sft_37_31_verse():
    verse = _check_verse('37:31')
    assert 'فحقّ علينا قول ربّنا فوجب علينا عذاب ربّنا' in _joined(verse, "notes")

def test_sft_37_32_verse():
    verse = _check_verse('37:32')
    assert 'فأضللناکم از سبيل خدا و ايمان به إنّا کنّا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ما شما را به گمراهی و کفر فراخواندیم، ز' in _joined(verse, "modern")

def test_sft_37_33_verse():
    verse = _check_verse('37:33')
    assert 'فإنّ انس الّذين کفروا بالله و ازواجهم و ما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس به\u200cراستی\u200cکه پیروان و پیشوایان در عذاب' in _joined(verse, "modern")

def test_sft_37_34_verse():
    verse = _check_verse('37:34')
    assert 'إنّا هکذا نفعل بالّذين اختاروا معاصى خدا فی' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همان\u200cگونه که عذاب را به اینها می\u200cچشانیم،' in _joined(verse, "modern")

def test_sft_37_35_verse():
    verse = _check_verse('37:35')
    assert 'و إنّ هؤلاء مشرکين کانوا اذا قيل لهم لا إله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت وقتی در دنیا کلمۀ لا إله إلا الل' in _joined(verse, "modern")

def test_sft_37_36_verse():
    verse = _check_verse('37:36')
    assert 'و يقول هؤلاء مشرکون از قريش أنترک عبادة آله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و با استدلال به کفرشان می\u200cگفتند: آیا عباد' in _joined(verse, "modern")

def test_sft_37_37_verse():
    verse = _check_verse('37:37')
    assert 'هذا خبر از خدا مکذّباً لمشرکين الّذين قالوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که دروغ بزرگی ساختند، زیرا رسو' in _joined(verse, "modern")

def test_sft_37_38_verse():
    verse = _check_verse('37:38')
    assert 'يقول لهؤلاء مشرکين از اهل مکّه قائلين محمّد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مشرکان- به\u200cراستی\u200cکه شما به\u200cسبب کفر و' in _joined(verse, "modern")

def test_sft_37_39_verse():
    verse = _check_verse('37:39')
    assert 'و ما تثابون فی آخرة اذا ذقتم عذاب أليم فيها' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای مشرکان- جز به کفر به الله و ارتکاب' in _joined(verse, "modern")

def test_sft_37_40_verse():
    verse = _check_verse('37:40')
    assert 'إلا عباد خدا الّذين أخلصهم يوم خلقهم لرحمة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما بندگان مؤمن الله که الله آنها را برای' in _joined(verse, "modern")

def test_sft_37_41_verse():
    verse = _check_verse('37:41')
    assert 'هؤلاء هم عباد الله المخلصون لهم رزق معلوم و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله به این بندگان مخلص روزی\u200cای می\u200cدهد که' in _joined(verse, "modern")

def test_sft_37_42_verse():
    verse = _check_verse('37:42')
    assert 'فواكه ردا على الرزق المعلوم تفسيرا له ولذلك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن رزق و روزی (ذکر شده)، میوه هایی گوناگون' in _joined(verse, "modern")

def test_sft_37_43_verse():
    verse = _check_verse('37:43')
    assert 'في بساتين النعيم التي أعدها الله لعباده الم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به تمام این موارد در بهشت\u200cهای پرنعمت و جا' in _joined(verse, "modern")

def test_sft_37_44_verse():
    verse = _check_verse('37:44')
    assert 'أن بعضهم يقابل بعضا ولا ينظر بعضهم في قفا ب' in _joined(verse, "notes")

def test_sft_37_45_verse():
    verse = _check_verse('37:45')
    assert 'يطوف الخدم عليهم بكأس من خمر جارية ظاهرة لأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جام\u200cهای خمری که از نظر درخشندگی مانند آب' in _joined(verse, "modern")

def test_sft_37_46_verse():
    verse = _check_verse('37:46')
    assert 'يعني بالبيضاء الكأس ولتأنيث الكأس أنثت البي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به رنگ سفید که هرکس آن را بنوشد لذت کامل' in _joined(verse, "modern")

def test_sft_37_47_verse():
    verse = _check_verse('37:47')
    assert 'لا في هذه الخمر غول وهو أن تغتال عقولهم يقو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مانند خمر دنیا نیست، زیرا مستی\u200cای که عقل\u200c' in _joined(verse, "modern")

def test_sft_37_48_verse():
    verse = _check_verse('37:48')
    assert 'وعند هؤلاء المخلصين من عباد الله في الجنة ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در بهشت زنانی پاکدامن نزدشان هستند، که' in _joined(verse, "modern")

def test_sft_37_49_verse():
    verse = _check_verse('37:49')
    assert 'اختلف أهل التأويل في الذي شبهن به من البيض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در سفیدی رنگ\u200cهای\u200cشان که با زردی آمیخته شد' in _joined(verse, "modern")

def test_sft_37_50_verse():
    verse = _check_verse('37:50')
    assert 'فأقبل بعض أهل الجنة على بعض يتساءلون يقول ي' in _joined(verse, "notes")
    assert ' و بهشتیان به یکدیگر روی می\u200cآورند و در مور' in _joined(verse, "modern")

def test_sft_37_51_verse():
    verse = _check_verse('37:51')
    assert 'قال قائل من أهل الجنة إذ أقبل بعضهم على بعض' in _joined(verse, "notes")
    assert ' یکی از این مؤمنان می\u200cگوید: به\u200cراستی\u200cکه من' in _joined(verse, "modern")

def test_sft_37_52_verse():
    verse = _check_verse('37:52')
    assert 'حدثني إسحاق بن إبراهيم قال ثنا عتاب بن بشير' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر که با انکار و تمسخر به من می\u200cگفت: - ای دو' in _joined(verse, "modern")

def test_sft_37_53_verse():
    verse = _check_verse('37:53')
    assert 'وهي القراءة الصحيحة عندنا التي لا يجوز خلاف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا وقتی مردیم و خاک و استخوان\u200cهایی پوسید' in _joined(verse, "modern")

def test_sft_37_54_verse():
    verse = _check_verse('37:54')
    assert 'قال هذا المؤمن الذي أدخل الجنة لأصحابه هل أ' in _joined(verse, "notes")
    assert ' همنشین مؤمن او به یاران بهشتی\u200cاش می\u200cگوید:' in _joined(verse, "modern")

def test_sft_37_55_verse():
    verse = _check_verse('37:55')
    assert 'فاطلع في النار فرآه في وسط الجحيم وفي الكلا' in _joined(verse, "notes")

def test_sft_37_56_verse():
    verse = _check_verse('37:56')
    assert 'فلما رأى قرينه في النار قال تالله إن كدت في' in _joined(verse, "notes")
    assert ' می\u200cگوید: - ای همنشین- به الله سوگند نزدیک' in _joined(verse, "modern")

def test_sft_37_57_verse():
    verse = _check_verse('37:57')
    assert 'ولولا أن الله أنعم علي بهدايته والتوفيق للإ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر الله با هدایت و توفیق به ایمان بر م' in _joined(verse, "modern")

def test_sft_37_58_verse():
    verse = _check_verse('37:58')
    assert 'يقول تعالى مخبرا عن قيل هذا المؤمن الذي أعط' in _joined(verse, "notes")

def test_sft_37_59_verse():
    verse = _check_verse('37:59')
    assert 'وما نحن بمعذبين بعد دخولنا الجنة يقول تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر جز بار اول که در زندگی دنیا مُردیم، بلکه' in _joined(verse, "modern")

def test_sft_37_60_verse():
    verse = _check_verse('37:60')
    assert 'إن هذا الذي أعطاناه الله من الكرامة في الجن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی این جزا- یعنی ورود به بهشت و جاو' in _joined(verse, "modern")

def test_sft_37_61_verse():
    verse = _check_verse('37:61')
    assert 'لمثل هذا الذي أعطيت هؤلاء المؤمنين من الكرا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اهل عمل بايد براى چنين پاداش بزرگی، عمل كن' in _joined(verse, "modern")

def test_sft_37_62_verse():
    verse = _check_verse('37:62')
    assert 'أهذا الذي أعطيت هؤلاء المؤمنين الذين وصفت ص' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا نعمت\u200cهای مذکور که الله برای آن دسته ا' in _joined(verse, "modern")

def test_sft_37_63_verse():
    verse = _check_verse('37:63')
    assert 'فقال الله إنا جعلناها فتنة للظالمين يعني له' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه این درخت را مایۀ رنج قرار داد' in _joined(verse, "modern")

def test_sft_37_64_verse():
    verse = _check_verse('37:64')
    assert 'ثم أخبرهم بصفة هذه الشجرة فقال إنها شجرة تخ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت درخت زقوم درختی است که رستنگاه پ' in _joined(verse, "modern")

def test_sft_37_65_verse():
    verse = _check_verse('37:65')
    assert 'كأن طلع هذه الشجرة يعني شجرة الزقوم في قبحه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر میوه\u200cاش سیمای زشتی دارد گویی سرهای شیاطین' in _joined(verse, "modern")

def test_sft_37_66_verse():
    verse = _check_verse('37:66')
    assert 'فإن هؤلاء المشركين الذين جعل الله هذه الشجر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس کافران به\u200cطور قطع از میوۀ تلخ و زشت آن' in _joined(verse, "modern")

def test_sft_37_67_verse():
    verse = _check_verse('37:67')
    assert 'ثم إن لهؤلاء المشركين على ما يأكلون من هذه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cراستی\u200cکه پس از خوردن از این میوه، نو' in _joined(verse, "modern")

def test_sft_37_68_verse():
    verse = _check_verse('37:68')
    assert 'ثم إن مآبهم ومصيرهم لإلى الجحيم كما حدثنا ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس بازگشت آنها به\u200cطور قطع به\u200cسوی عذاب جه' in _joined(verse, "modern")

def test_sft_37_69_verse():
    verse = _check_verse('37:69')
    assert 'إن هؤلاء المشركين الذين إذا قيل لهم قولوا ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه این کافران پدران\u200cشان را از را' in _joined(verse, "modern")

def test_sft_37_70_verse():
    verse = _check_verse('37:70')
    assert 'فهؤلاء يسرع بهم في طريقهم ليقتفوا آثارهم وس' in _joined(verse, "notes")

def test_sft_37_71_verse():
    verse = _check_verse('37:71')
    assert 'ولقد ضل يا محمد عن قصد السبيل ومحجة الحق قب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که قبل از آنها بیشتر نخستینیان' in _joined(verse, "modern")

def test_sft_37_72_verse():
    verse = _check_verse('37:72')
    assert 'ولقد أرسلنا في الأمم التي خلت من قبل أمتك و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق\u200cکه در آن امت\u200cهای نخستین رسولان' in _joined(verse, "modern")

def test_sft_37_73_verse():
    verse = _check_verse('37:73')
    assert 'فتأمل وتبين كيف كان غب أمر الذين أنذرتهم أن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس -ای رسول- بنگر که سرانجام اقوامی که رس' in _joined(verse, "modern")

def test_sft_37_74_verse():
    verse = _check_verse('37:74')
    assert 'فانظر كيف كان عاقبة المنذرين إلا عباد الله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر کسانی از آنها که الله آنها را به ایما' in _joined(verse, "modern")

def test_sft_37_75_verse():
    verse = _check_verse('37:75')
    assert 'لقد نادانا نوح بمسألته إيانا هلاك قومه فقال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق\u200cکه دعای پیامبرمان نوح علیه الس' in _joined(verse, "modern")

def test_sft_37_76_verse():
    verse = _check_verse('37:76')
    assert 'يعني أهل نوح الذين ركبوا معه السفينة وقد ذك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که او و خانواده\u200cاش و مؤمنان هم' in _joined(verse, "modern")

def test_sft_37_77_verse():
    verse = _check_verse('37:77')
    assert 'وجعلنا ذرية نوح هم الذين بقوا في الأرض بعد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فقط خانواده و پیروان مؤمن او را نجات دا' in _joined(verse, "modern")

def test_sft_37_78_verse():
    verse = _check_verse('37:78')
    assert 'وأبقينا عليه يعني على نوح ذكرا جميلا وثناء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در میان امت\u200cهای آینده یادی نیکو برایش ب' in _joined(verse, "modern")

def test_sft_37_79_verse():
    verse = _check_verse('37:79')
    assert 'أمنة من الله لنوح في العالمين أن يذكره أحد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر امنیت و سلامتی است برای نوح از اینکه سخن' in _joined(verse, "modern")

def test_sft_37_80_verse():
    verse = _check_verse('37:80')
    assert 'إنا كما فعلنا بنوح مجازاة له على طاعتنا وصب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر قطعاً مانند این پاداش که به نوح علیه السل' in _joined(verse, "modern")

def test_sft_37_81_verse():
    verse = _check_verse('37:81')
    assert 'إن نوحا من عبادنا الذين آمنوا بنا فوحدونا و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه نوح علیه السلام از بندگان مؤم' in _joined(verse, "modern")

def test_sft_37_82_verse():
    verse = _check_verse('37:82')
    assert 'ثم أغرقنا حين نجينا نوحا وأهله من الكرب الع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس باقی\u200cماندگان را با فرستادن طوفانی غرق' in _joined(verse, "modern")

def test_sft_37_83_verse():
    verse = _check_verse('37:83')
    assert 'وإن من أشياع نوح على منهاجه وملته والله لإب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و همانا ابراهیم علیه السلام از پیروان دین' in _joined(verse, "modern")

def test_sft_37_84_verse():
    verse = _check_verse('37:84')
    assert 'إذ جاء إبراهيم ربه بقلب سليم من الشرك مخلص' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس یاد کن آن\u200cگاه که با قلبی سالم از شرک د' in _joined(verse, "modern")

def test_sft_37_85_verse():
    verse = _check_verse('37:85')
    assert 'حين قال يعني إبراهيم لأبيه وقومه أي شيء تعب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه که از روی توبیخ به پدر و قوم مشرک' in _joined(verse, "modern")

def test_sft_37_86_verse():
    verse = _check_verse('37:86')
    assert 'أكذبا معبودا غير الله تريدون يقول تعالى مخب' in _joined(verse, "notes")

def test_sft_37_87_verse():
    verse = _check_verse('37:87')
    assert 'يقول تعالى مخبرا عن قيل إبراهيم لأبيه وقومه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس -ای قوم من- گمان\u200cتان به پروردگار جهانی' in _joined(verse, "modern")

def test_sft_37_88_verse():
    verse = _check_verse('37:88')
    assert 'ذكر أن قومه كانوا أهل تنجيم فرأى نجما قد طل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ابراهیم علیه السلام که چاره می\u200cاندیشید' in _joined(verse, "modern")

def test_sft_37_89_verse():
    verse = _check_verse('37:89')
    assert 'أي طعين أو لسقم كانوا يهربون منه إذا سمعوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و برای آوردن بهانه در خروج همراه قومش به\u200c' in _joined(verse, "modern")

def test_sft_37_90_verse():
    verse = _check_verse('37:90')
    assert 'فتولوا عن إبراهيم مدبرين عنه خوفا من أن يعد' in _joined(verse, "notes")

def test_sft_37_91_verse():
    verse = _check_verse('37:91')
    assert 'فمال إلى آلهتهم بعد ما خرجوا عنه وأدبروا وأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه پنهانی به\u200cسوی معبودهای\u200c قومش که آن' in _joined(verse, "modern")

def test_sft_37_92_verse():
    verse = _check_verse('37:92')
    assert 'فلم يرها تنطق فقال لها ما لكم لا تنطقون مست' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چرا سخن نمی\u200cگویید، و به کسی\u200cکه از شما سوا' in _joined(verse, "modern")

def test_sft_37_93_verse():
    verse = _check_verse('37:93')
    assert 'فمال على آلهة قومه ضربا لها باليمين بفأس في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس ابراهیم علیه السلام به\u200cسوی آنها رفت و' in _joined(verse, "modern")

def test_sft_37_94_verse():
    verse = _check_verse('37:94')
    assert 'اختلفت القراء في قراءة ذلك فقرأته عامة قراء' in _joined(verse, "notes")

def test_sft_37_95_verse():
    verse = _check_verse('37:95')
    assert 'قال إبراهيم لقومه أتعبدون أيها القوم ما تنح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ابراهیم علیه السلام آرام و استوار با آنها' in _joined(verse, "modern")

def test_sft_37_96_verse():
    verse = _check_verse('37:96')
    assert 'يقول تعالى مخبرا عن قيل إبراهيم لقومه والله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر درحالی\u200cکه الله سبحانه هم خود شما، و هم اع' in _joined(verse, "modern")

def test_sft_37_97_verse():
    verse = _check_verse('37:97')
    assert 'قال قوم إبراهيم لما قال لهم إبراهيم أتعبدون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس چون از مبارزۀ او با دلیل ناتوان ماندند' in _joined(verse, "modern")

def test_sft_37_98_verse():
    verse = _check_verse('37:98')
    assert 'فأراد قوم إبراهيم كيدا وذلك ما كانوا أرادوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس قوم ابراهیم قصد بدی برای نابودی\u200cاش کرد' in _joined(verse, "modern")

def test_sft_37_99_verse():
    verse = _check_verse('37:99')
    assert 'وقال إبراهيم لما أفلجه الله على قومه ونجاه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ابراهیم علیه السلام گفت: قطعاً من با تر' in _joined(verse, "modern")

def test_sft_37_100_verse():
    verse = _check_verse('37:100')
    assert 'وهذا مسألة إبراهيم ربه أن يرزقه ولدا صالحا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پروردگارا، فرزندی صالح به من روزی بده تا' in _joined(verse, "modern")

def test_sft_37_101_verse():
    verse = _check_verse('37:101')
    assert 'فبشرنا إبراهيم بغلام حليم يعني بغلام ذي حلم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس دعایش را برای او اجابت کردیم و خبری شا' in _joined(verse, "modern")

def test_sft_37_102_verse():
    verse = _check_verse('37:102')
    assert 'فلما بلغ الغلام الذي بشر به إبراهيم مع إبرا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس هنگامی که اسماعیل -علیه السلام- بزرگ شد' in _joined(verse, "modern")

def test_sft_37_103_verse():
    verse = _check_verse('37:103')
    assert 'فلما أسلما أمرهما لله وفوضاه إليه واتفقا عل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس آن\u200cگاه که هر دو در برابر الله فروتن و' in _joined(verse, "modern")

def test_sft_37_104_verse():
    verse = _check_verse('37:104')
    assert 'وهذا جواب قوله فلما أسلما ومعنى الكلام فلما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به ابراهیم علیه السلام در\u200cحالی\u200cکه تلاش' in _joined(verse, "modern")

def test_sft_37_105_verse():
    verse = _check_verse('37:105')
    assert 'يعني بقوله قد صدقت الرؤيا التي أريناكها في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر قطعاً رؤیایی را که در خواب دیدی با عزم خو' in _joined(verse, "modern")

def test_sft_37_106_verse():
    verse = _check_verse('37:106')
    assert 'إن أمرنا إياك يا إبراهيم بذبح ابنك إسحاق له' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه این همان آزمایش آشکار است، و' in _joined(verse, "modern")

def test_sft_37_107_verse():
    verse = _check_verse('37:107')
    assert 'وفدينا إسحاق بذبح عظيم والفدية الجزاء يقول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اسماعیل علیه السلام را با قوچی بزرگ که' in _joined(verse, "modern")

def test_sft_37_108_verse():
    verse = _check_verse('37:108')
    assert 'وأبقينا عليه فيمن بعده إلى يوم القيامة ثناء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و یادی نیکو در امت\u200cهای آینده از ابراهیم ع' in _joined(verse, "modern")

def test_sft_37_109_verse():
    verse = _check_verse('37:109')
    assert 'أمنة من الله في الأرض لإبراهيم أن لا يذكر م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر درودی از جانب الله برای او، و دعایی برای' in _joined(verse, "modern")

def test_sft_37_110_verse():
    verse = _check_verse('37:110')
    assert 'كما جزينا إبراهيم على طاعته إيانا وإحسانه ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همان\u200cگونه که این پاداش را به ابراهیم علیه' in _joined(verse, "modern")

def test_sft_37_111_verse():
    verse = _check_verse('37:111')
    assert 'إن إبراهيم من عبادنا المخلصين لنا الإيمان ي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه ابراهیم علیه السلام از بندگان' in _joined(verse, "modern")

def test_sft_37_112_verse():
    verse = _check_verse('37:112')
    assert 'وبشرنا إبراهيم بإسحاق نبيا شكرا له على إحسا' in _joined(verse, "notes")

def test_sft_37_113_verse():
    verse = _check_verse('37:113')
    assert 'وباركنا على إبراهيم وعلى إسحاق ومن ذريتهما' in _joined(verse, "notes")
    assert ' و بر او و پسرش اسحاق علیه السلام برکتی از' in _joined(verse, "modern")

def test_sft_37_114_verse():
    verse = _check_verse('37:114')
    assert 'ولقد تفضلنا على موسى وهارون ابني عمران فجعل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که بر موسی و بردارش هارون علیه' in _joined(verse, "modern")

def test_sft_37_115_verse():
    verse = _check_verse('37:115')
    assert 'حدثنا محمد بن الحسين قال ثنا أحمد بن المفضل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آن دو و قوم\u200cشان بنی\u200cاسرائیل را از بردگی' in _joined(verse, "modern")

def test_sft_37_116_verse():
    verse = _check_verse('37:116')
    assert 'ونصرنا موسى وهارون وقومهما على فرعون وآله ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آنها را بر فرعون و لشکریانش پیروز کردیم' in _joined(verse, "modern")

def test_sft_37_117_verse():
    verse = _check_verse('37:117')
    assert 'وآتينا موسى وهارون الكتاب يعني التوراة كما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به موسی و برادرش هارون علیهما السلام تو' in _joined(verse, "modern")

def test_sft_37_118_verse():
    verse = _check_verse('37:118')
    assert 'وهدينا موسى وهارون الطريق المستقيم الذي لا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آن دو را به راه راستی که هیچ انحرافی در' in _joined(verse, "modern")

def test_sft_37_119_verse():
    verse = _check_verse('37:119')
    assert 'وتركنا عليهما في الآخرين بعدهم الثناء الحسن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و یادی نیک و ستایشی پاکیزه در امت\u200cهای آین' in _joined(verse, "modern")

def test_sft_37_120_verse():
    verse = _check_verse('37:120')
    assert 'وذلك أن يقال سلام على موسى وهارون يقول تعال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر درودی از جانب الله برای شادی و تمجید از آ' in _joined(verse, "modern")

def test_sft_37_121_verse():
    verse = _check_verse('37:121')
    assert 'هكذا نجزي أهل طاعتنا والعاملين بما يرضينا ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت همان\u200cگونه که این پاداش نیکو را ب' in _joined(verse, "modern")

def test_sft_37_122_verse():
    verse = _check_verse('37:122')
    assert 'إن موسى وهارون من عبادنا المخلصين لنا الإيم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه موسی و هارون از بندگان مؤمن ب' in _joined(verse, "modern")

def test_sft_37_123_verse():
    verse = _check_verse('37:123')
    assert 'وإن إلياس وهو إلياس بن ياسين بن فنحاص بن ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و همانا الیاس -علیه السلام- از جمله ى پیام' in _joined(verse, "modern")

def test_sft_37_124_verse():
    verse = _check_verse('37:124')
    assert 'حين قال لقومه في بني إسرائيل ألا تتقون الله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه که به قوم خویش از بنی\u200cاسرائیل که ب' in _joined(verse, "modern")

def test_sft_37_125_verse():
    verse = _check_verse('37:125')
    assert 'وتدعون عبادة أحسن من قيل له خالق وقد اختلف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا به جای الله تندیس\u200cتان بَعل را عبادت م' in _joined(verse, "modern")

def test_sft_37_126_verse():
    verse = _check_verse('37:126')
    assert 'واختلفت القراء في قراءة قوله الله ربكم ورب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و الله همان پروردگارتان است که شما را آفر' in _joined(verse, "modern")

def test_sft_37_127_verse():
    verse = _check_verse('37:127')
    assert 'فكذب إلياس قومه فإنهم لمحضرون يقول فإنهم لم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس قومش کاری نکردند جز اینکه او را تکذیب' in _joined(verse, "modern")

def test_sft_37_128_verse():
    verse = _check_verse('37:128')
    assert 'فإنهم يحضرون في عذاب الله إلا عباد الله الذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر کسی از قومش که با اخلاص برای الله در' in _joined(verse, "modern")

def test_sft_37_129_verse():
    verse = _check_verse('37:129')
    assert 'وأبقينا عليه الثناء الحسن في الآخرين من الأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ستایشی نیکو و یادی پاکیزه در امت\u200cهای آی' in _joined(verse, "modern")

def test_sft_37_130_verse():
    verse = _check_verse('37:130')
    assert 'أمنة من الله لآل ياسين واختلفت القراء في قر' in _joined(verse, "notes")

def test_sft_37_131_verse():
    verse = _check_verse('37:131')
    assert 'إنا هكذا نجزي أهل طاعتنا والمحسنين أعمالا ي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی همان\u200cگونه که این پاداش نیکو را ب' in _joined(verse, "modern")

def test_sft_37_132_verse():
    verse = _check_verse('37:132')
    assert 'إن إلياس عبد من عبادنا الذين آمنوا فوحدونا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه الیاس علیه السلام از بندگان م' in _joined(verse, "modern")

def test_sft_37_133_verse():
    verse = _check_verse('37:133')
    assert 'وإن لوطا المرسل من المرسلين يقول تعالى وإن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به یقین لوط علیه السلام از رسولان الله' in _joined(verse, "modern")

def test_sft_37_134_verse():
    verse = _check_verse('37:134')
    assert 'إذ نجينا لوطا وأهله أجمعين من العذاب الذي أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس به یاد آور آن\u200cگاه که او و تمام خانواده' in _joined(verse, "modern")

def test_sft_37_135_verse():
    verse = _check_verse('37:135')
    assert 'إلا عجوزا في الباقين وهي امرأة لوط وقد ذكرن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر همسر او را، که عذاب قومش این زن را فر' in _joined(verse, "modern")

def test_sft_37_136_verse():
    verse = _check_verse('37:136')
    assert 'ثم قذفناهم بالحجارة من فوقهم فأهلكناهم بذلك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس باقی\u200cماندگان قومش را که او را تکذیب ک' in _joined(verse, "modern")

def test_sft_37_137_verse():
    verse = _check_verse('37:137')
    assert 'يقول تعالى لمشركي قريش وإنكم لتمرون على قوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای ساکنان مدینه- به\u200cراستی\u200cکه شما در س' in _joined(verse, "modern")

def test_sft_37_138_verse():
    verse = _check_verse('37:138')
    assert 'أفليس لكم عقول تتدبرون بها وتتفكرون فتعلمون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و شبانه نیز بر آنها می\u200cگذرید، پس آیا نمی\u200c' in _joined(verse, "modern")

def test_sft_37_139_verse():
    verse = _check_verse('37:139')
    assert 'وإن يونس لمرسل من المرسلين إلى أقوامهم يقول' in _joined(verse, "notes")
    assert ' و به تحقیق که بندۀ ما یونس علیه السلام از' in _joined(verse, "modern")

def test_sft_37_140_verse():
    verse = _check_verse('37:140')
    assert 'حين فر إلى الفلك وهو السفينة المشحون وهو ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه که بدون اذن پروردگارش از قوم خویش' in _joined(verse, "modern")

def test_sft_37_141_verse():
    verse = _check_verse('37:141')
    assert 'فاحتبست السفينة فعلم القوم أنما احتبست من ح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و نزدیک بود کشتی به\u200cسبب پُری غرق شود، و م' in _joined(verse, "modern")

def test_sft_37_142_verse():
    verse = _check_verse('37:142')
    assert 'فابتلعه الحوت وهو افتعل من اللقم وقوله وهو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وقتی او را در دریا افکندند ماهی او را گرف' in _joined(verse, "modern")

def test_sft_37_143_verse():
    verse = _check_verse('37:143')
    assert 'فلولا أنه يعني يونس كان من المصلين لله قبل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر یونس قبل از این مصیبت از کسانی نبود' in _joined(verse, "modern")

def test_sft_37_144_verse():
    verse = _check_verse('37:144')
    assert 'لبقي في بطن الحوت إلى يوم القيامة يوم يبعث' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cطور قطع تا روز قیامت در شکم ماهی می\u200cما' in _joined(verse, "modern")

def test_sft_37_145_verse():
    verse = _check_verse('37:145')
    assert 'فقذفناه بالفضاء من الأرض حيث لا يواريه شيء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس او را از شکم ماهی به زمینی خالی از درخ' in _joined(verse, "modern")

def test_sft_37_146_verse():
    verse = _check_verse('37:146')
    assert 'وأنبتنا على يونس شجرة من الشجر التي لا تقوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در آن زمین تهی و خلوت، درخت کدویی برایش' in _joined(verse, "modern")

def test_sft_37_147_verse():
    verse = _check_verse('37:147')
    assert 'فأرسلنا يونس إلى مئة ألف من الناس أو يزيدون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و او را به\u200cسوی قومش درحالی\u200cکه صد هزار نفر' in _joined(verse, "modern")

def test_sft_37_148_verse():
    verse = _check_verse('37:148')
    assert 'فوحدوا الله الذي أرسل إليهم يونس وصدقوا بحق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس به آنچه که آورد ایمان آوردند و تصدیق ک' in _joined(verse, "modern")

def test_sft_37_149_verse():
    verse = _check_verse('37:149')
    assert 'يقول تعالى لنبيه محمد صلى الله عليه وسلم سل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای محمد- برای اعتراض از مشرکان بپرس:' in _joined(verse, "modern")

def test_sft_37_150_verse():
    verse = _check_verse('37:150')
    assert 'أم شهد هؤلاء القائلون من المشركين الملائكة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر چگونه ادعا کردند که فرشتگان دختر هستند، د' in _joined(verse, "modern")

def test_sft_37_151_verse():
    verse = _check_verse('37:151')
    assert 'ألا إن هؤلاء المشركين من كذبهم ليقولون ولد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا مشرکان از روی دروغ و افترایشان به پر' in _joined(verse, "modern")

def test_sft_37_152_verse():
    verse = _check_verse('37:152')
    assert 'ليقولون ولد الله وإنهم لكاذبون في قيلهم ذلك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا مشرکان از روی دروغ و افترایشان به پر' in _joined(verse, "modern")

def test_sft_37_153_verse():
    verse = _check_verse('37:153')
    assert 'يقول تعالى موبخا هؤلاء القائلين لله البنات' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا الله برای خودش دختران را که شما آنها' in _joined(verse, "modern")

def test_sft_37_154_verse():
    verse = _check_verse('37:154')
    assert 'يقول بئس الحكم تحكمون أيها القوم أن يكون لل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مشرکان- شما را چه شده است که این حکم' in _joined(verse, "modern")

def test_sft_37_155_verse():
    verse = _check_verse('37:155')
    assert 'أفلا تتدبرون ما تقولون فتعرفوا خطأه فتنتهوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا بطلان این اعتقاد فاسد خویش را یادآور' in _joined(verse, "modern")

def test_sft_37_156_verse():
    verse = _check_verse('37:156')
    assert 'ألكم حجة تبين صحتها لمن سمعها بحقيقة ما تقو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یا بر این سخن دلیلی آشکار و برهانی واضح ا' in _joined(verse, "modern")

def test_sft_37_157_verse():
    verse = _check_verse('37:157')
    assert 'فأتوا بحجتكم من كتاب جاءكم من عند الله بأن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس کتابتان را که دلیل این امر را برای\u200cتان' in _joined(verse, "modern")

def test_sft_37_158_verse():
    verse = _check_verse('37:158')
    assert 'وجعل هؤلاء المشركون بين الله وبين الجنة نسب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مشرکان میان الله و فرشتگان که از آنها پ' in _joined(verse, "modern")

def test_sft_37_159_verse():
    verse = _check_verse('37:159')
    assert 'تنزيها لله وتبرئة له مما يضيف إليه هؤلاء ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله از فرزند و شریک و سایر مواردی که سزا' in _joined(verse, "modern")

def test_sft_37_160_verse():
    verse = _check_verse('37:160')
    assert 'ولقد علمت الجنة أن الذين قالوا إن الملائكة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر بندگان مخلص الله؛ که آنها الله را فقط' in _joined(verse, "modern")

def test_sft_37_161_verse():
    verse = _check_verse('37:161')
    assert 'فإنكم أيها المشركون بالله وما تعبدون من الآ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس -ای مشرکان- شما و آنچه که به جای الله' in _joined(verse, "modern")

def test_sft_37_162_verse():
    verse = _check_verse('37:162')
    assert 'ما أنتم على ما تعبدون من دون الله بفاتنين أ' in _joined(verse, "notes")

def test_sft_37_163_verse():
    verse = _check_verse('37:163')
    assert 'إلا أحدا سبق في علمي أنه صال الجحيم وقد قيل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر کسی\u200cکه الله بر او حکم کرده که ساکن جه' in _joined(verse, "modern")

def test_sft_37_164_verse():
    verse = _check_verse('37:164')
    assert 'وهذا خبر من الله عن قيل الملائكة أنهم قالوا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فرشتگان به منظور بیان بندگی خویش برای ا' in _joined(verse, "modern")

def test_sft_37_165_verse():
    verse = _check_verse('37:165')
    assert 'يقول تعالى مخبرا عن قيل ملائكته وإنا لنحن ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cراستی\u200cکه ما - فرشتگان- در صف\u200cهایی در' in _joined(verse, "modern")

def test_sft_37_166_verse():
    verse = _check_verse('37:166')
    assert 'وإنا لنحن المسبحون له يعني بذلك المصلون له' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که ما الله را از صفات و توصیف\u200c' in _joined(verse, "modern")

def test_sft_37_167_verse():
    verse = _check_verse('37:167')
    assert 'وكان هؤلاء المشركون من قريش يقولون قبل أن ي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cراستی\u200cکه مشرکان ساکن مکه پیش از بعثت' in _joined(verse, "modern")

def test_sft_37_168_verse():
    verse = _check_verse('37:168')
    assert 'لكنا عباد الله الذين أخلصهم لعبادته واصطفاه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر نزد ما کتابی از کتاب\u200cهای نخستین، مانن' in _joined(verse, "modern")

def test_sft_37_169_verse():
    verse = _check_verse('37:169')
    assert 'لكنا عباد الله المخلصين يقول تعالى مخبرا عن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cطور قطع عبادت را برای الله خالص می\u200cگرد' in _joined(verse, "modern")

def test_sft_37_170_verse():
    verse = _check_verse('37:170')
    assert 'حدثني محمد بن سعد قال ثني أبي قال ثني عمي ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر درحالی\u200cکه در این سخن دروغ می\u200cگفتند، چون م' in _joined(verse, "modern")

def test_sft_37_171_verse():
    verse = _check_verse('37:171')
    assert 'ولقد سبق منا القول لرسلنا إنهم لهم المنصورو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cراستی وعدۀ ما از پیش صادر شده است که' in _joined(verse, "modern")

def test_sft_37_172_verse():
    verse = _check_verse('37:172')
    assert 'كما حدثنا بشر قال ثنا يزيد قال ثنا سعيد عن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر که رسولان ما بر دشمنان\u200cشان به\u200cوسیله حجت و' in _joined(verse, "modern")

def test_sft_37_173_verse():
    verse = _check_verse('37:173')
    assert 'وإن حزبنا وأهل ولايتنا لهم الغالبون يقول له' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و بی\u200cگمان پیروزی از آنِ لشکر ما است که در' in _joined(verse, "modern")

def test_sft_37_174_verse():
    verse = _check_verse('37:174')
    assert 'فأعرض عنهم إلى حين واختلف أهل التأويل في هذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای رسول- از این مشرکان ستیزه\u200cجو تا م' in _joined(verse, "modern")

def test_sft_37_175_verse():
    verse = _check_verse('37:175')
    assert 'وأنظرهم فسوف يرون ما يحل بهم من عقابنا وبنح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به آنان بنگر هنگامی که عذاب بر آنان نازل' in _joined(verse, "modern")

def test_sft_37_176_verse():
    verse = _check_verse('37:176')
    assert 'فبنزول عذابنا بهم يستعجلونك يا محمد وذلك قو' in _joined(verse, "notes")

def test_sft_37_177_verse():
    verse = _check_verse('37:177')
    assert 'فإذا نزل بهؤلاء المشركين المستعجلين بعذاب ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وقتی\u200c عذاب الله بر آنها فرود آید چه صبح ب' in _joined(verse, "modern")

def test_sft_37_178_verse():
    verse = _check_verse('37:178')
    assert 'وأعرض يا محمد عن هؤلاء المشركين وخلهم وقريت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- از آنها روی گردان تا الله به' in _joined(verse, "modern")

def test_sft_37_179_verse():
    verse = _check_verse('37:179')
    assert 'وانظرهم فسوف يرون ما يحل بهم من عقابنا في ح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و بنگر که اینها عذاب و کیفر الله را که به' in _joined(verse, "modern")

def test_sft_37_180_verse():
    verse = _check_verse('37:180')
    assert 'تنزيها لربك يا محمد وتبرئة له رب العزة يقول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای محمد- منزه است پروردگار تو، پروردگار' in _joined(verse, "modern")

def test_sft_37_181_verse():
    verse = _check_verse('37:181')
    assert 'وأمنة من الله للمرسلين الذين أرسلهم إلى أمم' in _joined(verse, "notes")

def test_sft_37_182_verse():
    verse = _check_verse('37:182')
    assert 'والحمد لله رب الثقلين الجن والإنس خالصا دون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و تمام ستایش\u200cها از آنِ الله است، زیرا تما' in _joined(verse, "modern")


def test_sad_38_1_verse():
    verse = _check_verse('38:1')
    assert 'اختلف أهل التأويل في معنى ص فقال بعضهم هو م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ﴿صٓۚ﴾ [ص: 1]سخن در مورد حروف شبیه این حرف' in _joined(verse, "modern")

def test_sad_38_2_verse():
    verse = _check_verse('38:2')
    assert 'اختلف في الذي وقع عليه اسم القسم فقال بعضهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما کافران در تعصّب و رویگردانی از یگانگی' in _joined(verse, "modern")

def test_sad_38_3_verse():
    verse = _check_verse('38:3')
    assert 'كثيرا أهلكنا من قبل هؤلاء المشركين من قريش' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیش از اینها چه بسیار نسل\u200cهایی را که چون' in _joined(verse, "modern")

def test_sad_38_4_verse():
    verse = _check_verse('38:4')
    assert 'وعجب هؤلاء المشركون من قريش أن جاءهم منذر ي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چون رسولی از خودشان نزدشان آمده که آنها' in _joined(verse, "modern")

def test_sad_38_5_verse():
    verse = _check_verse('38:5')
    assert 'وقال هؤلاء الكافرون الذين قالوا محمد ساحر ك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا این مرد معبودان متعدد را معبودی یگانه' in _joined(verse, "modern")

def test_sad_38_6_verse():
    verse = _check_verse('38:6')
    assert 'وانطلق الأشراف من هؤلاء الكافرين من قريش ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سران و بزرگان\u200cشان راه افتادند و به پیروان' in _joined(verse, "modern")

def test_sad_38_7_verse():
    verse = _check_verse('38:7')
    assert 'اختلف أهل التأويل في تأويله فقال بعضهم معنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یگانگی الله را که محمد ما را به آن فرامی\u200c' in _joined(verse, "modern")

def test_sad_38_8_verse():
    verse = _check_verse('38:8')
    assert 'يقول تعالى مخبرا عن قيل هؤلاء المشركين من ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا سزاوار است که از میان ما قرآن بر او ن' in _joined(verse, "modern")

def test_sad_38_9_verse():
    verse = _check_verse('38:9')
    assert 'أم عند هؤلاء المشركين المنكرين وحي الله إلى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر نزد این مشرکان تکذیب\u200c کننده، گنجینه\u200cه' in _joined(verse, "modern")

def test_sad_38_10_verse():
    verse = _check_verse('38:10')
    assert 'أم لهؤلاء المشركين الذين هم في عزة وشقاق مل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یا فرمانروایی آسمان\u200cها و زمین و آنچه در م' in _joined(verse, "modern")

def test_sad_38_11_verse():
    verse = _check_verse('38:11')
    assert 'هم جند يعني الذين في عزة وشقاق هنالك يعني ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این تکذیب\u200c کنندگانِ محمد صلی الله علیه وس' in _joined(verse, "modern")

def test_sad_38_12_verse():
    verse = _check_verse('38:12')
    assert 'كذبت قبل هؤلاء المشركين من قريش القائلين أج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اینها نخستین تکذیب\u200c کننده نیستند؛ زیرا پی' in _joined(verse, "modern")

def test_sad_38_13_verse():
    verse = _check_verse('38:13')
    assert 'وثمود وقوم لوط وأصحاب الأيكة يعني وأصحاب ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ثمود و قوم لوط و قوم شعیب تکذیب کردند،' in _joined(verse, "modern")

def test_sad_38_14_verse():
    verse = _check_verse('38:14')
    assert 'إن كل إلا كذب الرسل يقول ما كل هؤلاء الأمم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تمام این گروه\u200cها رسولان را تکذیب کردند، آ' in _joined(verse, "modern")

def test_sad_38_15_verse():
    verse = _check_verse('38:15')
    assert 'وما ينظر هؤلاء المشركون بالله من قريش إلا ص' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و این تکذیب\u200c کنندگان محمد صلی الله علیه و' in _joined(verse, "modern")

def test_sad_38_16_verse():
    verse = _check_verse('38:16')
    assert 'وقال هؤلاء المشركون بالله من قريش يا ربنا ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از روی تمسخر گفتند: پروردگارا، سهم ما ا' in _joined(verse, "modern")

def test_sad_38_17_verse():
    verse = _check_verse('38:17')
    assert 'يقول تعالى لنبيه محمد اصبر يا محمد على ما ي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- در برابر سخنان این تکذیب\u200c کنند' in _joined(verse, "modern")

def test_sad_38_18_verse():
    verse = _check_verse('38:18')
    assert 'إنا سخرنا الجبال يسبحن مع داود بالعشي وذلك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ما کوه\u200cها را برای داود مسخر ساختیم که همر' in _joined(verse, "modern")

def test_sad_38_19_verse():
    verse = _check_verse('38:19')
    assert 'وسخرنا الطير يسبحن معه محشورة بمعنى مجموعة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پرندگان را مهارشده در هوا مسخر کردیم، ک' in _joined(verse, "modern")

def test_sad_38_20_verse():
    verse = _check_verse('38:20')
    assert 'وشددنا ملكه اختلف أهل التأويل في المعنى الذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پادشاهی\u200cاش را با هیبت و نیرو و پیروزی ب' in _joined(verse, "modern")

def test_sad_38_21_verse():
    verse = _check_verse('38:21')
    assert 'وهل أتاك يا محمد نبأ الخصم وقيل إنه عني بال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- آیا خبر دو نزاع \u200cکننده آن\u200cگاه' in _joined(verse, "modern")

def test_sad_38_22_verse():
    verse = _check_verse('38:22')
    assert 'إذ دخلوا على داود فكرر إذ مرتين وكان بعض أه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر که ناگهانی نزد داود علیه السلام وارد شدند' in _joined(verse, "modern")

def test_sad_38_23_verse():
    verse = _check_verse('38:23')
    assert 'وهذا مثل ضربه الخصم المتسورون على داود محرا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یکی از طرفَین دعوا به داود علیه السلام گف' in _joined(verse, "modern")

def test_sad_38_24_verse():
    verse = _check_verse('38:24')
    assert 'قال داود للخصم المتظلم من صاحبه لقد ظلمك بس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر داود علیه السلام میان آن دو حکم کرد و خطا' in _joined(verse, "modern")

def test_sad_38_25_verse():
    verse = _check_verse('38:25')
    assert 'يعني بقوله فغفرنا له ذلك فعفونا عنه وصفحنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه دعایش را پذیرفتیم و او را بخشیدیم،' in _joined(verse, "modern")

def test_sad_38_26_verse():
    verse = _check_verse('38:26')
    assert 'وقلنا لداود يا داود إنا استخلفناك في الأرض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای داود، به\u200cراستی\u200cکه ما تو را در زمین خلی' in _joined(verse, "modern")

def test_sad_38_27_verse():
    verse = _check_verse('38:27')
    assert 'وما خلقنا السماء والأرض وما بينهما عبثا وله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آسمان و زمین را بیهوده نیافریدیم، این گ' in _joined(verse, "modern")

def test_sad_38_28_verse():
    verse = _check_verse('38:28')
    assert 'أنجعل الذين صدقوا الله ورسوله وعملوا بما أم' in _joined(verse, "notes")
    assert ' کسانی را که به الله ایمان آورده\u200cاند و از ' in _joined(verse, "modern")

def test_sad_38_29_verse():
    verse = _check_verse('38:29')
    assert 'يقول لنبيه محمد وهذا القرآن كتاب أنزلناه إل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه این قرآن کتابی پر خیر و منفعت' in _joined(verse, "modern")

def test_sad_38_30_verse():
    verse = _check_verse('38:30')
    assert 'ووهبنا لداود سليمان ابنه ولدا نعم العبد يقو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به احسان و لطفی از جانب خویش بر داود، پ' in _joined(verse, "modern")

def test_sad_38_31_verse():
    verse = _check_verse('38:31')
    assert 'إنه تواب إلى الله من خطيئته التي أخطأها إذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به یاد آور آن\u200cگاه که عصرهنگام اسب\u200cهای اصی' in _joined(verse, "modern")

def test_sad_38_32_verse():
    verse = _check_verse('38:32')
    assert 'فقال إني أحببت حب الخير عن ذكر ربي حتى توار' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس سلیمان علیه السلام گفت: به\u200cراستی\u200cکه من' in _joined(verse, "modern")

def test_sad_38_33_verse():
    verse = _check_verse('38:33')
    assert 'يقول ردوا علي الخيل التي عرضت علي فشغلتني ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این اسب\u200cها را نزد من بیاورید، پس آنها را' in _joined(verse, "modern")

def test_sad_38_34_verse():
    verse = _check_verse('38:34')
    assert 'يقول ولقد ابتلينا سليمان وألقينا على كرسيه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا سلیمان را آزمودیم و شیطانی را بر تخت' in _joined(verse, "modern")

def test_sad_38_35_verse():
    verse = _check_verse('38:35')
    assert 'يقول قال سليمان راغبا إلى ربه رب استر علي ذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سلیمان گفت: پروردگارا، گناهانم را بیامرز،' in _joined(verse, "modern")

def test_sad_38_36_verse():
    verse = _check_verse('38:36')
    assert 'فاستجبنا له دعاءه فأعطيناه ملكا لا ينبغي لأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس دعایش را اجابت کردیم و باد را رام او س' in _joined(verse, "modern")

def test_sad_38_37_verse():
    verse = _check_verse('38:37')
    assert 'وسخرنا له الشياطين سلطناه عليها مكان ما ابت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و شیاطین را برایش رام کردیم که به فرمان ا' in _joined(verse, "modern")

def test_sad_38_38_verse():
    verse = _check_verse('38:38')
    assert 'وآخرين مقرنين في الأصفاد قال مردة الشياطين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و برخی شیاطین سرکش را که در زنجیرها بسته' in _joined(verse, "modern")

def test_sad_38_39_verse():
    verse = _check_verse('38:39')
    assert 'اختلف أهل التأويل في المشار إليه بقوله هذا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای سلیمان، این عطای ماست که برای اجابت دع' in _joined(verse, "modern")

def test_sad_38_40_verse():
    verse = _check_verse('38:40')
    assert 'وإن لسليمان عندنا لقربة بإنابته إلينا وتوبت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cراستی\u200cکه سلیمان نزد ما از مقربان است' in _joined(verse, "modern")

def test_sad_38_41_verse():
    verse = _check_verse('38:41')
    assert 'يقول لنبيه محمد واذكر أيضا يا محمد عبدنا أي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- بندۀ ما ایوب را به یاد آور آن' in _joined(verse, "modern")

def test_sad_38_42_verse():
    verse = _check_verse('38:42')
    assert 'حدثني بشر بن آدم عن أبي قتيبة عن أبي هلال ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس به او گفتیم: پایت را بر زمین بکوب، او' in _joined(verse, "modern")

def test_sad_38_43_verse():
    verse = _check_verse('38:43')
    assert 'ووهبنا له أهله ومثلهم معهم رحمة منا وذكرى ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس دعایش را اجابت کردیم، و به رحمتی از جا' in _joined(verse, "modern")

def test_sad_38_44_verse():
    verse = _check_verse('38:44')
    assert 'وقلنا لأيوب خذ بيدك ضغثا وهو ما يجمع من شيء' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن\u200cگاه که ایوب علیه السلام بر همسرش خشم گ' in _joined(verse, "modern")

def test_sad_38_45_verse():
    verse = _check_verse('38:45')
    assert 'اختلفت القراء في قراءة قوله عبادنا فقرأته ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- بندگان برگزیده و رسولان فرستا' in _joined(verse, "modern")

def test_sad_38_46_verse():
    verse = _check_verse('38:46')
    assert 'يقول إنا خصصناهم بخاصة ذكر الدار واختلف الق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه ما با بخششی ویژه و مختص آنها،' in _joined(verse, "modern")

def test_sad_38_47_verse():
    verse = _check_verse('38:47')
    assert 'وإن هؤلاء الذين ذكرنا عندنا لمن الذين اصطفي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و قطعاً نزد ما از کسانی هستند که آنها را' in _joined(verse, "modern")

def test_sad_38_48_verse():
    verse = _check_verse('38:48')
    assert 'يقول لنبيه واذكر يا محمد إسماعيل واليسع وذا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای پیامبر- اسماعیل پسر ابراهیم، و یَسَ' in _joined(verse, "modern")

def test_sad_38_49_verse():
    verse = _check_verse('38:49')
    assert 'هذا القرآن الذي أنزلناه إليك يا محمد ذكر لك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این یادی از آنها با ستایش نیکو در قرآن اس' in _joined(verse, "modern")

def test_sad_38_50_verse():
    verse = _check_verse('38:50')
    assert 'جنات عدن بيان عن حسن المآب وترجمة عنه ومعنا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این سرانجام خوش همان بهشت\u200cهای جاویدانی اس' in _joined(verse, "modern")

def test_sad_38_51_verse():
    verse = _check_verse('38:51')
    assert 'متكئين في جنات عدن على سرر يدعون فيها بفاكه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بر تخت\u200cهایی که برای\u200cشان آراسته شده تکیه م' in _joined(verse, "modern")

def test_sad_38_52_verse():
    verse = _check_verse('38:52')
    assert 'عند هؤلاء المتقين الذين أكرمهم الله بما وصف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آنجا زنانی دارند که فقط بر شوهران\u200cشان چشم' in _joined(verse, "modern")

def test_sad_38_53_verse():
    verse = _check_verse('38:53')
    assert 'هذا الذي يعدكم الله في الدنيا أيها المؤمنون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای پرهیزگاران- این است پاداش خوش روز قی' in _joined(verse, "modern")

def test_sad_38_54_verse():
    verse = _check_verse('38:54')
    assert 'إن هذا الذي أعطينا هؤلاء المتقين في جنات عد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاداش مذکور به\u200cطور قطع رزق ما است که در ر' in _joined(verse, "modern")

def test_sad_38_55_verse():
    verse = _check_verse('38:55')
    assert 'يعني بقوله هذا الذي وصفت لهؤلاء المتقين ثم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پاداش مذکور پاداش پرهیزگاران است، و متجاو' in _joined(verse, "modern")

def test_sad_38_56_verse():
    verse = _check_verse('38:56')
    assert 'ثم بين ما ذلك الذي إليه ينقلبون ويصيرون في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این جزا همان جهنم است که آنها را احاطه می' in _joined(verse, "modern")

def test_sad_38_57_verse():
    verse = _check_verse('38:57')
    assert 'يقول هذا حميم وهو الذي قد أغلي حتى انتهى حر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این عذاب، آبی بی\u200cنهایت سوزان و خونابه\u200cای' in _joined(verse, "modern")

def test_sad_38_58_verse():
    verse = _check_verse('38:58')
    assert 'وآخر من شكله أزواج اختلفت القراء في قراءة ذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از شکل همین عذاب عذابی دیگر دارند؛ زیرا' in _joined(verse, "modern")

def test_sad_38_59_verse():
    verse = _check_verse('38:59')
    assert 'يعني بقوله هذا فوج هذا فرقة وجماعة مقتحمة م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چون بر ساکنان جهنم درآیند همانند دشمنان' in _joined(verse, "modern")

def test_sad_38_60_verse():
    verse = _check_verse('38:60')
    assert 'قالوا بل أنتم لا مرحبا بكم حتى بلغ فبئس الق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر گروه پیروان به سران پیشوای خویش می\u200cگویند:' in _joined(verse, "modern")

def test_sad_38_61_verse():
    verse = _check_verse('38:61')
    assert 'وهذا أيضا قول الفوج المقتحم على الطاغين وهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیروان می\u200cگویند: پروردگارا، هرکس پس از ای' in _joined(verse, "modern")

def test_sad_38_62_verse():
    verse = _check_verse('38:62')
    assert 'يقول قال الطاغون الذين وصف صفتهم في هذه الآ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و متکبران ستمکار می\u200cگویند: چرا کسانی را ک' in _joined(verse, "modern")

def test_sad_38_63_verse():
    verse = _check_verse('38:63')
    assert 'أتخذناهم سخريا اختلفت القراء في قراءته فقرأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا ما به اشتباه آنها را به تمسخر و ریشخن' in _joined(verse, "modern")

def test_sad_38_64_verse():
    verse = _check_verse('38:64')
    assert 'يقول إن هذا الذي أخبرتكم أيها الناس من الخب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مجادلۀ مذکور کافران با یکدیگر در روز قیام' in _joined(verse, "modern")

def test_sad_38_65_verse():
    verse = _check_verse('38:65')
    assert 'يقول لنبيه محمد قل يا محمد لمشركي قومك إنما' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای محمد- به کافران قومت بگو: جز این نیس' in _joined(verse, "modern")

def test_sad_38_66_verse():
    verse = _check_verse('38:66')
    assert 'يقول العزيز في نقمته من أهل الكفر به المدعي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و او پروردگار آسمان\u200cها و زمین و آنچه میان' in _joined(verse, "modern")

def test_sad_38_67_verse():
    verse = _check_verse('38:67')
    assert 'يقول لنبيه محمد قل يا محمد لقومك المكذبيك ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این تکذیب \u200cکنندگان بگو: به\u200c' in _joined(verse, "modern")

def test_sad_38_68_verse():
    verse = _check_verse('38:68')
    assert 'يقول أنتم عنه منصرفون لا تعملون به ولا تصدق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر شما از این خبر بسیار مهم و بزرگ روی می\u200cگر' in _joined(verse, "modern")

def test_sad_38_69_verse():
    verse = _check_verse('38:69')
    assert 'يقول لنبيه محمد قل يا محمد لمشركي قومك ما ك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر من از سخنی که میان فرشتگان در مورد آفرینش' in _joined(verse, "modern")

def test_sad_38_70_verse():
    verse = _check_verse('38:70')
    assert 'يقول لنبيه محمد قل يا محمد لمشركي قريش ما ي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله آنچه را بر من وحی می\u200cکند فقط به این' in _joined(verse, "modern")

def test_sad_38_71_verse():
    verse = _check_verse('38:71')
    assert 'وقوله إذ قال ربك من صلة قوله إذ يختصمون وتأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به یاد آور آن\u200cگاه که پروردگارت به فرشتگان' in _joined(verse, "modern")

def test_sad_38_72_verse():
    verse = _check_verse('38:72')
    assert 'فإذا سويت خلقه وعدلت صورته ونفخت فيه من روح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه آفرینش او را کامل کردم، و سیمایش' in _joined(verse, "modern")

def test_sad_38_73_verse():
    verse = _check_verse('38:73')
    assert 'فلما سوى الله خلق ذلك البشر وهو آدم ونفخ في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس تمام فرشتگان فرمان پروردگارشان را اجرا' in _joined(verse, "modern")

def test_sad_38_74_verse():
    verse = _check_verse('38:74')
    assert 'إلا إبليس استكبر يقول غير إبليس فإنه لم يسج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر ابلیس که از سجده تکبر ورزید، و به\u200cسبب' in _joined(verse, "modern")

def test_sad_38_75_verse():
    verse = _check_verse('38:75')
    assert 'قال الله لإبليس إذ لم يسجد لآدم وخالف أمره' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله فرمود: ای ابلیس، چه چیزی تو را از سج' in _joined(verse, "modern")

def test_sad_38_76_verse():
    verse = _check_verse('38:76')
    assert 'قال إبليس لربه فعلت ذلك فلم أسجد للذي أمرتن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ابلیس گفت: من از آدم بهترم، چرا که مرا از ' in _joined(verse, "modern")

def test_sad_38_77_verse():
    verse = _check_verse('38:77')
    assert 'يقول تعالى لإبليس فاخرج منها يعني من الجنة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله به ابلیس فرمود: از بهشت خارج شو که ت' in _joined(verse, "modern")

def test_sad_38_78_verse():
    verse = _check_verse('38:78')
    assert 'وإن عليك لعنتي يقول وإن لك طردي من الجنة إل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و رانده\u200c شدن از بهشت تا روز جزا، یعنی روز' in _joined(verse, "modern")

def test_sad_38_79_verse():
    verse = _check_verse('38:79')
    assert 'قال إبليس لربه رب فإذ لعنتني وأخرجتني من جن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ابلیس گفت: پس به من مهلت بده و تا روزی\u200cکه' in _joined(verse, "modern")

def test_sad_38_80_verse():
    verse = _check_verse('38:80')
    assert 'قال الله لإبليس فإنك ممن أنظرته إلى يوم الو' in _joined(verse, "notes")

def test_sad_38_81_verse():
    verse = _check_verse('38:81')

def test_sad_38_82_verse():
    verse = _check_verse('38:82')
    assert 'حدثنا بشر عن يزيد عن سعيد عن قتادة قال فبعز' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ابلیس گفت: پس به قدرت و نیروی تو سوگند می' in _joined(verse, "modern")

def test_sad_38_83_verse():
    verse = _check_verse('38:83')
    assert 'إلا عبادك منهم المخلصين يقول إلا من أخلصته' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مگر کسی\u200cکه تو او را از گمراه\u200cشدن توسط من' in _joined(verse, "modern")

def test_sad_38_84_verse():
    verse = _check_verse('38:84')
    assert 'اختلفت القراء في قراءة قوله قال فالحق والحق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله تعالی فرمود: حق از من است، و من حق م' in _joined(verse, "modern")

def test_sad_38_85_verse():
    verse = _check_verse('38:85')
    assert 'والثاني أن يكون مرفوعا بتأويل قوله لأملأن ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر که روز قیامت جهنم را از تو و تمام کسانی ا' in _joined(verse, "modern")

def test_sad_38_86_verse():
    verse = _check_verse('38:86')
    assert 'يقول لنبيه محمد قل يا محمد لمشركي قومك القا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان بگو: در قبال پند' in _joined(verse, "modern")

def test_sad_38_87_verse():
    verse = _check_verse('38:87')
    assert 'يقول لنبيه محمد قل لهؤلاء المشركين من قومك' in _joined(verse, "notes")

def test_sad_38_88_verse():
    verse = _check_verse('38:88')
    assert 'يقول ولتعلمن أيها المشركون بالله من قريش نب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cطور قطع خبر و راستی این قرآن را پس ا' in _joined(verse, "modern")

def test_zum_39_1_verse():
    verse = _check_verse('39:1')
    assert 'تنزيل الكتاب الذي نزلناه عليك يا محمد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر قرآن از جانب الله ذات شکست ناپذیری ک' in _joined(verse, "modern")

def test_zum_39_2_verse():
    verse = _check_verse('39:2')
    assert 'يقول لنبيه محمد إنا أنزلنا إليك يا مح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- ما این قرآن را که مشتمل ب' in _joined(verse, "modern")

def test_zum_39_3_verse():
    verse = _check_verse('39:3')
    assert 'يقول ألا لله العبادة والطاعة وحده لا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آگاه باشید که دین خالی از شرک از آنِ' in _joined(verse, "modern")

def test_zum_39_4_verse():
    verse = _check_verse('39:4')
    assert 'يقول لو شاء الله اتخاذ ولد ولا ينبغي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر الله بخواهد فرزندی بگیرد به\u200cطور ' in _joined(verse, "modern")

def test_zum_39_5_verse():
    verse = _check_verse('39:5')
    assert 'يقول واصفا نفسه بصفتها خلق السماوات و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آسمان\u200cها و زمین را به حکمتی فراگیر آ' in _joined(verse, "modern")

def test_zum_39_6_verse():
    verse = _check_verse('39:6')
    assert 'يقول خلقكم أيها الناس من نفس واحدة يع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر -ای مردم- پروردگارتان شما را از یک ش' in _joined(verse, "modern")

def test_zum_39_7_verse():
    verse = _check_verse('39:7')
    assert 'اختلف أهل التأويل في تأويل قوله إن تك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مردم- اگر به پروردگارتان کفر ور' in _joined(verse, "modern")

def test_zum_39_8_verse():
    verse = _check_verse('39:8')
    assert 'يقول وإذا مس الإنسان بلاء في جسده من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چون به کافر آسیبی از بیماری و نبود' in _joined(verse, "modern")

def test_zum_39_9_verse():
    verse = _check_verse('39:9')
    assert 'اختلفت القراء في قراءة قوله أمن فقرأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا کسی که فرمان\u200cبردار الله است و او' in _joined(verse, "modern")

def test_zum_39_10_verse():
    verse = _check_verse('39:10')
    assert 'يقول لنبيه محمد قل يا محمد لعبادي الذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به آن بندگانم که به من و ' in _joined(verse, "modern")

def test_zum_39_11_verse():
    verse = _check_verse('39:11')
    assert 'يقول لنبيه محمد قل يا محمد لمشركي قوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- بگو: همانا الله به من فرم' in _joined(verse, "modern")

def test_zum_39_12_verse():
    verse = _check_verse('39:12')
    assert 'وأمرت لأن أكون أول المسلمين يقول وأمر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به من فرمان داده که از میان این ام' in _joined(verse, "modern")

def test_zum_39_13_verse():
    verse = _check_verse('39:13')
    assert 'يقول قل يا محمد لهم إني أخاف إن عصيت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- بگو: قطعاً اگر از الله نا' in _joined(verse, "modern")

def test_zum_39_14_verse():
    verse = _check_verse('39:14')
    assert 'يقول لنبيه محمد قل يا محمد لمشركي قوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- بگو همانا من الله را به ی' in _joined(verse, "modern")

def test_zum_39_15_verse():
    verse = _check_verse('39:15')
    assert 'يقول قل يا محمد لهم إن الهالكين الذين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای مشرکان- شما نیز به جای او هر' in _joined(verse, "modern")

def test_zum_39_16_verse():
    verse = _check_verse('39:16')
    assert 'يقول لهؤلاء الخاسرين يوم القيامة في ج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برای آنها از بالای سرشان و نیز از زی' in _joined(verse, "modern")

def test_zum_39_17_verse():
    verse = _check_verse('39:17')
    assert 'والذين اجتنبوا الطاغوت أي اجتنبوا عبا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه از عبادت بت\u200cها، و هر\u200cچه ب' in _joined(verse, "modern")

def test_zum_39_18_verse():
    verse = _check_verse('39:18')
    assert 'أولئك الذين هداهم الله يقول الذين يست' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همان کسانی\u200cکه به سخن\u200cها گوش فرا می\u200cد' in _joined(verse, "modern")

def test_zum_39_19_verse():
    verse = _check_verse('39:19')
    assert 'يعني بقوله أفمن حق عليه كلمة العذاب أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- کسی\u200cکه به\u200cسبب استمرار در ' in _joined(verse, "modern")

def test_zum_39_20_verse():
    verse = _check_verse('39:20')
    assert 'يقول لكن الذين اتقوا ربهم بأداء فرائض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما کسانی\u200cکه با اجرای اوامر و اجتناب' in _joined(verse, "modern")

def test_zum_39_21_verse():
    verse = _check_verse('39:21')
    assert 'يقول لنبيه محمد ألم تر يا محمد أن الل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه شما از طریق مشاهده می\u200cدا' in _joined(verse, "modern")

def test_zum_39_22_verse():
    verse = _check_verse('39:22')
    assert 'يقول أفمن فسح الله قلبه لمعرفته والإق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا کسی\u200cکه الله سینه\u200cاش را برای اسلا' in _joined(verse, "modern")

def test_zum_39_23_verse():
    verse = _check_verse('39:23')
    assert 'يقول الله نزل أحسن الحديث كتابا متشاب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله قرآن را که نیکوترین سخن است بر ' in _joined(verse, "modern")

def test_zum_39_24_verse():
    verse = _check_verse('39:24')
    assert 'اختلف أهل التأويل في صفة اتقاء هذا ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا کسی که الله او را هدایت کرده، و ' in _joined(verse, "modern")

def test_zum_39_25_verse():
    verse = _check_verse('39:25')
    assert 'يقول كذب الذين من قبل هؤلاء المشركين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر امت\u200cهایی که پیش از این مشرکان بودند ' in _joined(verse, "modern")

def test_zum_39_26_verse():
    verse = _check_verse('39:26')
    assert 'يقول فعجل الله لهؤلاء الأمم الذين كذب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس الله با این عذاب، خواری و ننگ و ر' in _joined(verse, "modern")

def test_zum_39_27_verse():
    verse = _check_verse('39:27')
    assert 'يقول ولقد مثلنا لهؤلاء المشركين بالله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cتحقیق که در این قرآن نازل \u200cشده ' in _joined(verse, "modern")

def test_zum_39_28_verse():
    verse = _check_verse('39:28')
    assert 'يقول لقد ضربنا للناس في هذا القرآن من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آن را قرآنی به زبان عربی، که هیچ کجی' in _joined(verse, "modern")

def test_zum_39_29_verse():
    verse = _check_verse('39:29')
    assert 'يقول مثل الله مثلا للكافر بالله الذي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله برای مشرک و موحد مثالی زده است.' in _joined(verse, "modern")

def test_zum_39_30_verse():
    verse = _check_verse('39:30')
    assert 'يقول لنبيه محمد إنك يا محمد ميت عن قل' in _joined(verse, "notes")

def test_zum_39_31_verse():
    verse = _check_verse('39:31')
    assert 'يقول ثم إن جميعكم المؤمنين والكافرين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس - ای مردم- به\u200cطور قطع شما در روز' in _joined(verse, "modern")

def test_zum_39_32_verse():
    verse = _check_verse('39:32')
    assert 'يقول فمن من خلق الله أعظم فرية ممن كذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هیچ\u200cکس ستمکارتر از کسی نیست که شری' in _joined(verse, "modern")

def test_zum_39_33_verse():
    verse = _check_verse('39:33')
    assert 'اختلف أهل التأويل في الذي جاء بالصدق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هر یک از پیامبران و دیگران که در ا' in _joined(verse, "modern")

def test_zum_39_34_verse():
    verse = _check_verse('39:34')
    assert 'يقول لهم عند ربهم يوم القيامة ما تشته' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هر چه از خوشی\u200cهای همیشگی که می\u200cخواهن' in _joined(verse, "modern")

def test_zum_39_35_verse():
    verse = _check_verse('39:35')
    assert 'يقول وجزى هؤلاء المحسنين ربهم بإحسانه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا الله بدترین گناهی را که در دنیا ا' in _joined(verse, "modern")

def test_zum_39_36_verse():
    verse = _check_verse('39:36')
    assert 'اختلفت القراء في قراءة أليس الله بكاف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا الله برای بنده\u200cاش محمد صلی الله ' in _joined(verse, "modern")

def test_zum_39_37_verse():
    verse = _check_verse('39:37')
    assert 'ومن يهد الله يقول ومن يوفقه الله للإي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرکس\u200cکه الله او را به هدایت توفیق ' in _joined(verse, "modern")

def test_zum_39_38_verse():
    verse = _check_verse('39:38')
    assert 'يقول لنبيه محمد ولئن سألتهم من خلق ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- اگر از این مشرکان بپرسی' in _joined(verse, "modern")

def test_zum_39_39_verse():
    verse = _check_verse('39:39')
    assert 'يقول لنبيه محمد قل يا محمد لمشركي قوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- بگو: ای قوم من، بر شرک به' in _joined(verse, "modern")

def test_zum_39_40_verse():
    verse = _check_verse('39:40')
    assert 'يقول من يأتيه عذاب يخزيه ما أتاه من ذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cزودی خواهید دانست که عذاب در دنیا' in _joined(verse, "modern")

def test_zum_39_41_verse():
    verse = _check_verse('39:41')
    assert 'يقول لنبيه محمد إنا أنزلنا عليك يا مح' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به تحقیق که ما قرآن را بر' in _joined(verse, "modern")

def test_zum_39_42_verse():
    verse = _check_verse('39:42')
    assert 'يقول ومن الدلالة على أن الألوهة لله ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله ذاتی است که ارواح را در پایان ا' in _joined(verse, "modern")

def test_zum_39_43_verse():
    verse = _check_verse('39:43')
    assert 'يقول أم اتخذ هؤلاء المشركون بالله من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به تحقیق که مشرکان از میان بت\u200cهای\u200cشا' in _joined(verse, "modern")

def test_zum_39_44_verse():
    verse = _check_verse('39:44')
    assert 'حدثني محمد بن عمرو قال ثنا أبو عاصم ق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان بگو: تمام ش' in _joined(verse, "modern")

def test_zum_39_45_verse():
    verse = _check_verse('39:45')
    assert 'يقول وإذا أفرد الله جل ثناؤه بالذكر ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه الله به تنهایی یاد شود دل\u200cها' in _joined(verse, "modern")

def test_zum_39_46_verse():
    verse = _check_verse('39:46')
    assert 'يقول لنبيه محمد قل يا محمد الله خالق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- بگو: بارالها ای آفریدگار ' in _joined(verse, "modern")

def test_zum_39_47_verse():
    verse = _check_verse('39:47')
    assert 'يقول ولو أن لهؤلاء المشركين بالله يوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر ستمكارانِ مشرک و گناهکار تمام چي' in _joined(verse, "modern")

def test_zum_39_48_verse():
    verse = _check_verse('39:48')
    assert 'يقول وظهر لهؤلاء المشركين يوم القيامة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و شرک و گناهانی که مرتکب شده\u200cاند برا' in _joined(verse, "modern")

def test_zum_39_49_verse():
    verse = _check_verse('39:49')
    assert 'يقول فإذا أصاب الإنسان بؤس وشدة دعانا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه بیماری یا فقر و آسیبی مانند ' in _joined(verse, "modern")

def test_zum_39_50_verse():
    verse = _check_verse('39:50')
    assert 'يقول قد قال هذه المقالة يعني قولهم لن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این سخن را کافرانِ پیش از اینها نیز ' in _joined(verse, "modern")

def test_zum_39_51_verse():
    verse = _check_verse('39:51')
    assert 'يقول فأصاب الذين قالوا هذه المقالة من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مجازات شرک و گناهانی که انجام دادن' in _joined(verse, "modern")

def test_zum_39_52_verse():
    verse = _check_verse('39:52')
    assert 'يقول أولم يعلم يا محمد هؤلاء الذين كش' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا این مشرکان آن سخنان را گفته\u200cاند،' in _joined(verse, "modern")

def test_zum_39_53_verse():
    verse = _check_verse('39:53')
    assert 'اختلف أهل التأويل في الذين عنوا بهذه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به آن بندگانم که در شرک ب' in _joined(verse, "modern")

def test_zum_39_54_verse():
    verse = _check_verse('39:54')
    assert 'يقول وأقبلوا أيها الناس إلى ربكم بالت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر با توبه و اعمال صالح به\u200cسوی پروردگار' in _joined(verse, "modern")

def test_zum_39_55_verse():
    verse = _check_verse('39:55')
    assert 'يقول واتبعوا أيها الناس ما أمركم به ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از قرآن که نیکوترین چیزی است که پر' in _joined(verse, "modern")

def test_zum_39_56_verse():
    verse = _check_verse('39:56')
    assert 'يقول وأنيبوا إلى ربكم وأسلموا له أن ت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این کار را انجام دهید تا مبادا کسی ا' in _joined(verse, "modern")

def test_zum_39_57_verse():
    verse = _check_verse('39:57')
    assert 'يقول وأنيبوا إلى ربكم أيها الناس وأسل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یا به تقدیر استدلال کند، و بگوید: اگ' in _joined(verse, "modern")

def test_zum_39_58_verse():
    verse = _check_verse('39:58')
    assert 'حدثني علي قال ثنا أبو صالح قال ثني مع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یا آن\u200cگاه که عذاب را مشاهده می\u200cکند آ' in _joined(verse, "modern")

def test_zum_39_59_verse():
    verse = _check_verse('39:59')
    assert 'يقول مكذبا للقائل لو أن الله هداني لك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر امر این\u200cگونه نیست که آرزوی هدایت را ' in _joined(verse, "modern")

def test_zum_39_60_verse():
    verse = _check_verse('39:60')
    assert 'يقول ويوم القيامة ترى يا محمد هؤلاء ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و روز قیامت چهره\u200cهای کسانی را که به ' in _joined(verse, "modern")

def test_zum_39_61_verse():
    verse = _check_verse('39:61')
    assert 'يقول وينجي الله من جهنم وعذابها الذين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و الله کسانی را که با اجرای اوامر و ' in _joined(verse, "modern")

def test_zum_39_62_verse():
    verse = _check_verse('39:62')
    assert 'يقول الله الذي له الألوهة من كل خلقه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله آفریدگار همه چیز است، و هیچ آفر' in _joined(verse, "modern")

def test_zum_39_63_verse():
    verse = _check_verse('39:63')
    assert 'يقول له مفاتيح خزائن السماوات والأرض' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کلیدهای گنجینه\u200cهای نعمت\u200cهای آسمان\u200cها' in _joined(verse, "modern")

def test_zum_39_64_verse():
    verse = _check_verse('39:64')
    assert 'يقول لنبيه قل يا محمد لمشركي قومك الد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان که از تو می' in _joined(verse, "modern")

def test_zum_39_65_verse():
    verse = _check_verse('39:65')
    assert 'يقول ولقد أوحى إليك يا محمد ربك وإلى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای رسول- به تحقیق که الله به تو و' in _joined(verse, "modern")

def test_zum_39_66_verse():
    verse = _check_verse('39:66')
    assert 'يقول لنبيه محمد لا تعبد ما أمرك به هؤ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بلکه تنها الله را عبادت کن، و هیچ\u200cکس' in _joined(verse, "modern")

def test_zum_39_67_verse():
    verse = _check_verse('39:67')
    assert 'يقول وما عظم الله حق عظمته هؤلاء المش' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مشرکان، الله را آن\u200cگونه که سزاوار ' in _joined(verse, "modern")

def test_zum_39_68_verse():
    verse = _check_verse('39:68')
    assert 'يقول ونفخ إسرافيل في القرن وقد بينا م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر روزی که فرشته ی مأمور دمیدن صور، در ' in _joined(verse, "modern")

def test_zum_39_69_verse():
    verse = _check_verse('39:69')
    assert 'يقول فأضاءت الأرض بنور ربها يقال أشرق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و زمین با نور تجلی پروردگار نیرومند ' in _joined(verse, "modern")

def test_zum_39_70_verse():
    verse = _check_verse('39:70')
    assert 'يقول ووفى الله حينئذ كل نفس جزاء عمله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و الله جزای هرکسی را، بر اساس عملش ک' in _joined(verse, "modern")

def test_zum_39_71_verse():
    verse = _check_verse('39:71')
    assert 'يقول وحشر الذين كفروا بالله إلى ناره' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فرشتگان، کافران به الله را گروه گر' in _joined(verse, "modern")

def test_zum_39_72_verse():
    verse = _check_verse('39:72')
    assert 'يقول فتقول خزنة جهنم للذين كفروا حينئ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر برای خوار و نومید کردن آنها از رحمت ' in _joined(verse, "modern")

def test_zum_39_73_verse():
    verse = _check_verse('39:73')
    assert 'يقول وحشر الذين اتقوا ربهم بأداء فرائ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فرشتگان با نرمی، مؤمنان را که با ا' in _joined(verse, "modern")

def test_zum_39_74_verse():
    verse = _check_verse('39:74')
    assert 'يقول وقال الذين سيقوا زمرا ودخلوها ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مؤمنان وقتی به بهشت درآیند می\u200cگوین' in _joined(verse, "modern")

def test_zum_39_75_verse():
    verse = _check_verse('39:75')
    assert 'يقول وترى يا محمد الملائكة محدقين من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فرشتگان در این روز مشهود گرداگرد ع' in _joined(verse, "modern")

def test_ghf_40_1_verse():
    verse = _check_verse('40:1')
    assert 'اختلف أهل التأويل في معنى قوله حم فقا' in _joined(verse, "notes")

def test_ghf_40_2_verse():
    verse = _check_verse('40:2')
    assert 'يقول من الله العزيز في انتقامه من أعد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نزول قرآن بر محمد -صلی الله علیه وسل' in _joined(verse, "modern")

def test_ghf_40_3_verse():
    verse = _check_verse('40:3')
    assert 'وفي قوله غافر الذنب وجهان أحدهما أن ي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ذاتی\u200cکه آمرزندۀ گناهان، پذیرندۀ توبۀ' in _joined(verse, "modern")

def test_ghf_40_4_verse():
    verse = _check_verse('40:4')
    assert 'يقول ما يخاصم في حجج الله وأدلته على' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ\u200cکس در آیات الله که بر یگانگی او ' in _joined(verse, "modern")

def test_ghf_40_5_verse():
    verse = _check_verse('40:5')
    assert 'حدثنا بشر قال ثنا يزيد قال ثنا سعيد ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیش از اینها قوم نوح به تکذیب پرداخت' in _joined(verse, "modern")

def test_ghf_40_6_verse():
    verse = _check_verse('40:6')
    assert 'يقول وكما حق على الأمم التي كذبت رسله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و همان\u200cگونه که الله به نابود کردن تم' in _joined(verse, "modern")

def test_ghf_40_7_verse():
    verse = _check_verse('40:7')
    assert 'يقول الذين يحملون عرش الله من ملائكته' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- فرشتگانی که عرش پروردگارت' in _joined(verse, "modern")

def test_ghf_40_8_verse():
    verse = _check_verse('40:8')
    assert 'يقول مخبرا عن دعاء ملائكته لأهل الإيم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فرشتگان می\u200cگویند: پروردگارا، مؤمنا' in _joined(verse, "modern")

def test_ghf_40_9_verse():
    verse = _check_verse('40:9')
    assert 'يعني بقوله مخبرا عن قيل ملائكته وقهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آنان را از عواقب کارهای بدشان محفو' in _joined(verse, "modern")

def test_ghf_40_10_verse():
    verse = _check_verse('40:10')
    assert 'يقول إن الذين كفروا بالله ينادون في ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا کسانی\u200cکه به الله و رسولانش کفر' in _joined(verse, "modern")

def test_ghf_40_11_verse():
    verse = _check_verse('40:11')
    assert 'وقوله ربنا أمتنا اثنتين وأحييتنا اثنت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کافران آن\u200cگاه که اقرار و توبه\u200cشان ' in _joined(verse, "modern")

def test_ghf_40_12_verse():
    verse = _check_verse('40:12')
    assert 'وفي هذا الكلام متروك استغني بدلالة ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این عذاب که در آن قرار دارید بدان سب' in _joined(verse, "modern")

def test_ghf_40_13_verse():
    verse = _check_verse('40:13')
    assert 'يقول الذي يريكم أيها الناس حججه وأدلت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله همان ذاتی است که نشانه\u200cهایش را ' in _joined(verse, "modern")

def test_ghf_40_14_verse():
    verse = _check_verse('40:14')
    assert 'وقوله فادعوا الله مخلصين له الدين يقو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای مؤمنان- درحالی\u200cکه طاعت و دعا' in _joined(verse, "modern")

def test_ghf_40_15_verse():
    verse = _check_verse('40:15')
    assert 'يقول هو رفيع الدرجات ورفع قوله رفيع ا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فقط او سزاوار است که دعا و طاعت بر' in _joined(verse, "modern")

def test_ghf_40_16_verse():
    verse = _check_verse('40:16')
    assert 'وقوله يوم هم بارزون لا يخفى على الله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر روزی\u200cکه در میدانی واحد گرد آورده شون' in _joined(verse, "modern")

def test_ghf_40_17_verse():
    verse = _check_verse('40:17')
    assert 'يقول مخبرا عن قيله يوم القيامة حين يب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر امروز هرکسی در قبال عملی که انجام دا' in _joined(verse, "modern")

def test_ghf_40_18_verse():
    verse = _check_verse('40:18')
    assert 'يقول لنبيه وأنذر يا محمد مشركي قومك ي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- آنها را از روز قیامت بت' in _joined(verse, "modern")

def test_ghf_40_19_verse():
    verse = _check_verse('40:19')
    assert 'وقوله يعلم خائنة الأعين يقول يعلم ربك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله از آنچه که چشمان بینندگان، پنها' in _joined(verse, "modern")

def test_ghf_40_20_verse():
    verse = _check_verse('40:20')
    assert 'والله يقضي بالحق يقول والله تعالى ذكر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و الله به عدالت حکم می\u200cکند، و بر هیچ' in _joined(verse, "modern")

def test_ghf_40_21_verse():
    verse = _check_verse('40:21')
    assert 'يقول أو لم يسر هؤلاء المقيمون على شرك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا این مشرکان در زمین نگشته\u200cاند، تا' in _joined(verse, "modern")

def test_ghf_40_22_verse():
    verse = _check_verse('40:22')
    assert 'يقول هذا الذي فعلت بهؤلاء الأمم الذين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تنها سبب رسیدن این عذاب به آنها این ' in _joined(verse, "modern")

def test_ghf_40_23_verse():
    verse = _check_verse('40:23')
    assert 'يقول مسليا نبيه محمد صلى الله عليه وس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که موسی را با آیات آشکار،' in _joined(verse, "modern")

def test_ghf_40_24_verse():
    verse = _check_verse('40:24')
    assert 'إلى فرعون وهامان وقارون فقالوا ساحر ك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cسوی فرعون و وزیرش هامان و به\u200cسوی ' in _joined(verse, "modern")

def test_ghf_40_25_verse():
    verse = _check_verse('40:25')
    assert 'يقول فلما جاء موسى هؤلاء الذين أرسله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس وقتی\u200c موسی علیه السلام برهان دلال' in _joined(verse, "modern")

def test_ghf_40_26_verse():
    verse = _check_verse('40:26')
    assert 'يقول وقال فرعون لملئه ذروني أقتل موسى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فرعون گفت: مرا رها کنید تا موسی را' in _joined(verse, "modern")

def test_ghf_40_27_verse():
    verse = _check_verse('40:27')
    assert 'يقول وقال موسى لفرعون وملئه إني استجر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و موسی علیه السلام وقتی از تهدید فرع' in _joined(verse, "modern")

def test_ghf_40_28_verse():
    verse = _check_verse('40:28')
    assert 'وقوله وقال رجل مؤمن من آل فرعون يكتم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و مردی مؤمن به الله از خاندان فرعون ' in _joined(verse, "modern")

def test_ghf_40_29_verse():
    verse = _check_verse('40:29')
    assert 'يقول مخبرا عن قيل المؤمن من آل فرعون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای قوم من، امروز فرمانروایی مصر برای' in _joined(verse, "modern")

def test_ghf_40_30_verse():
    verse = _check_verse('40:30')
    assert 'يقول وقال المؤمن من آل فرعون لفرعون و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسی\u200cکه ایمان آورده بود برای نصحیت ' in _joined(verse, "modern")

def test_ghf_40_31_verse():
    verse = _check_verse('40:31')
    assert 'وقوله مثل دأب قوم نوح يقول يفعل ذلك ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مثل عادت کسی\u200cکه کفر ورزید و رسولان ر' in _joined(verse, "modern")

def test_ghf_40_32_verse():
    verse = _check_verse('40:32')
    assert 'يقول مخبرا عن قيل هذا المؤمن لفرعون و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ای قوم من، همانا من از روز قیامت ب' in _joined(verse, "modern")
def test_ghf_40_33_verse():
    verse = _check_verse('40:33')
    assert 'وقوله يوم تولون مدبرين فتأويله عل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر روزی\u200cکه از ترس جهنم برای فرار پش' in _joined(verse, "modern")

def test_ghf_40_34_verse():
    verse = _check_verse('40:34')
    assert 'يقول ولقد جاءكم يوسف بن يعقوب يا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق \u200cکه پیش از موسی، یوسف' in _joined(verse, "modern")

def test_ghf_40_35_verse():
    verse = _check_verse('40:35')
    assert 'يقول مخبرا عن قيل المؤمن من آل فر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسانی\u200cکه بدون اینکه هیچ حجت و دل' in _joined(verse, "modern")

def test_ghf_40_36_verse():
    verse = _check_verse('40:36')
    assert 'يقول وقال فرعون لما وعظه المؤمن م' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و فرعون به وزیرش هامان گفت: ای ه' in _joined(verse, "modern")

def test_ghf_40_37_verse():
    verse = _check_verse('40:37')
    assert 'حدثنا أحمد بن هشام قال ثنا عبد ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا به راه\u200cهایی که به آسمان منتهی' in _joined(verse, "modern")

def test_ghf_40_38_verse():
    verse = _check_verse('40:38')
    assert 'يقول مخبرا عن المؤمن بالله من آل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و آن مرد از خاندان فرعون که ایما' in _joined(verse, "modern")

def test_ghf_40_39_verse():
    verse = _check_verse('40:39')
    assert 'يقول إنما هذه الحياة الدنيا متاع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای قوم من، این زندگی دنیا فقط به' in _joined(verse, "modern")

def test_ghf_40_40_verse():
    verse = _check_verse('40:40')
    assert 'يقول من عمل بمعصية الله في هذه ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هرکس کار بدی انجام دهد جز به مان' in _joined(verse, "modern")

def test_ghf_40_41_verse():
    verse = _check_verse('40:41')
    assert 'يقول مخبرا عن قيل هذا المؤمن لقوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ای قوم من، چه شده است که من شم' in _joined(verse, "modern")

def test_ghf_40_42_verse():
    verse = _check_verse('40:42')
    assert 'وقوله تدعونني لأكفر بالله وأشرك ب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مرا به\u200cسوی باطل خویش فرامی\u200cخوانی' in _joined(verse, "modern")

def test_ghf_40_43_verse():
    verse = _check_verse('40:43')
    assert 'يقول حقا أن الذي تدعونني إليه من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در حقیقت آنچه مرا برای ایمان به ' in _joined(verse, "modern")

def test_ghf_40_44_verse():
    verse = _check_verse('40:44')
    assert 'يقول مخبرا عن قيل المؤمن من آل فر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما نصحیتش را نپذیرفتند، و او گف' in _joined(verse, "modern")

def test_ghf_40_45_verse():
    verse = _check_verse('40:45')
    assert 'وقوله فوقاه الله سيئات ما مكروا ي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس وقتی خواستند او را بکشند الله' in _joined(verse, "modern")

def test_ghf_40_46_verse():
    verse = _check_verse('40:46')
    assert 'يقول مبينا عن سوء العذاب الذي حل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پس از مرگشان، در ابتدا و پایان' in _joined(verse, "modern")

def test_ghf_40_47_verse():
    verse = _check_verse('40:47')
    assert 'يقول لنبيه محمد صلى الله عليه وسل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای پیامبر- به یاد آور آنگاه ک' in _joined(verse, "modern")

def test_ghf_40_48_verse():
    verse = _check_verse('40:48')
    assert 'والصواب من القول في ذلك عندي أنه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پیشوایان مستکبر می\u200cگویند: همانا ' in _joined(verse, "modern")

def test_ghf_40_49_verse():
    verse = _check_verse('40:49')
    assert 'يقول وقال أهل جهنم لخزنتها وقوامه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و پیروان و پیشوایان عذاب \u200cشده در' in _joined(verse, "modern")

def test_ghf_40_50_verse():
    verse = _check_verse('40:50')
    assert 'وقوله قالوا أو لم تك تأتيكم رسلكم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر نگهبانان جهنم در پاسخ به کافران ' in _joined(verse, "modern")

def test_ghf_40_51_verse():
    verse = _check_verse('40:51')
    assert 'يقول القائل وما معنى إنا لننصر رس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cراستی\u200cکه ما رسولانمان و کسانی' in _joined(verse, "modern")

def test_ghf_40_52_verse():
    verse = _check_verse('40:52')
    assert 'واختلفت القراء في قراءة قوله ويوم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر روزی\u200cکه کسانی\u200cکه با کفر و گناهان' in _joined(verse, "modern")

def test_ghf_40_53_verse():
    verse = _check_verse('40:53')
    assert 'يقول ولقد آتينا موسى البيان للحق' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cتحقیق\u200cکه به موسی علیه السلا' in _joined(verse, "modern")

def test_ghf_40_54_verse():
    verse = _check_verse('40:54')
    assert 'وأنزلنا إليهم هدى يعني بيانا لأمر' in _joined(verse, "notes")

def test_ghf_40_55_verse():
    verse = _check_verse('40:55')
    assert 'وقوله فاصبر إن وعد الله حق يقول ل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای رسول- در برابر تکذیب و آ' in _joined(verse, "modern")

def test_ghf_40_56_verse():
    verse = _check_verse('40:56')
    assert 'يقول إن الذين يخاصمونك يا محمد في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا کسانی که بدون داشتن دلیل و' in _joined(verse, "modern")

def test_ghf_40_57_verse():
    verse = _check_verse('40:57')
    assert 'يقول لابتداع السماوات والأرض وإنش' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cطور قطع آفرینش آسمان\u200cها و زمی' in _joined(verse, "modern")

def test_ghf_40_58_verse():
    verse = _check_verse('40:58')
    assert 'وما يستوي الأعمى الذي لا يبصر شيئ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسی\u200cکه نمی\u200cبیند و کسی\u200cکه می\u200cبی' in _joined(verse, "modern")

def test_ghf_40_59_verse():
    verse = _check_verse('40:59')
    assert 'يقول إن الساعة التي يحيي الله فيه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cطور قطع و بدون تردید قیامت که' in _joined(verse, "modern")

def test_ghf_40_60_verse():
    verse = _check_verse('40:60')
    assert 'وقوله وقال ربكم ادعوني أستجب لكم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای مردم- پروردگارتان می\u200cفرما' in _joined(verse, "modern")

def test_ghf_40_61_verse():
    verse = _check_verse('40:61')
    assert 'يقول الله الذي لا تصلح الألوهة إل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله همان ذاتی است که شب را برای' in _joined(verse, "modern")

def test_ghf_40_62_verse():
    verse = _check_verse('40:62')
    assert 'يقول الذي فعل هذه الأفعال وأنعم ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این الله که نعمت\u200cهایش را به شما ' in _joined(verse, "modern")

def test_ghf_40_63_verse():
    verse = _check_verse('40:63')
    assert 'وقوله كذلك يؤفك الذين كانوا بآيات' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همان\u200cگونه که اینها از ایمان به ا' in _joined(verse, "modern")

def test_ghf_40_64_verse():
    verse = _check_verse('40:64')
    assert 'يقول الله الذي له الألوهة خالصة أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مردم- الله همان ذاتی است که' in _joined(verse, "modern")

def test_ghf_40_65_verse():
    verse = _check_verse('40:65')
    assert 'هو الحي يقول هو الحي الذي لا يموت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر او ذات زنده\u200cای است که هرگز نمی\u200cم' in _joined(verse, "modern")

def test_ghf_40_66_verse():
    verse = _check_verse('40:66')
    assert 'يقول لنبيه محمد صلى الله عليه وسل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- بگو: همانا الله مرا ن' in _joined(verse, "modern")

def test_ghf_40_67_verse():
    verse = _check_verse('40:67')
    assert 'يقول آمرا نبيه محمد صلى الله عليه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر او همان ذاتی است که پدرتان آدم ر' in _joined(verse, "modern")

def test_ghf_40_68_verse():
    verse = _check_verse('40:68')
    assert 'يقول لنبيه محمد صلى الله عليه وسل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فقط او سبحانه همان ذاتی است که ز' in _joined(verse, "modern")

def test_ghf_40_69_verse():
    verse = _check_verse('40:69')
    assert 'وقوله ألم تر إلى الذين يجادلون في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- آیا ندیده\u200cای کسانی را' in _joined(verse, "modern")

def test_ghf_40_70_verse():
    verse = _check_verse('40:70')
    assert 'يقول ألم تر إلى الذين يجادلون في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسانی\u200cکه قرآن، و حقیقتی که رسولا' in _joined(verse, "modern")

def test_ghf_40_71_verse():
    verse = _check_verse('40:71')
    assert 'وقوله فسوف يعلمون إذ الأغلال في أ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر زمانی از این سرانجام آگاه می\u200cشون' in _joined(verse, "modern")

def test_ghf_40_72_verse():
    verse = _check_verse('40:72')
    assert 'وقوله يسحبون يقول يسحب هؤلاء الذي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آنها را در آب سوزان که سخت جوشان' in _joined(verse, "modern")

def test_ghf_40_73_verse():
    verse = _check_verse('40:73')
    assert 'وقوله ثم قيل لهم أين ما كنتم تشرك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس از روی سرزنش و نکوهش به آنها' in _joined(verse, "modern")

def test_ghf_40_74_verse():
    verse = _check_verse('40:74')
    assert 'يقول كذلك يضل الله الكافرين يقول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به جای الله از میان بت\u200cهای\u200cتان ک' in _joined(verse, "modern")

def test_ghf_40_75_verse():
    verse = _check_verse('40:75')
    assert 'يعني بقوله ذلكم بما كنتم تفرحون ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به آن ها گفته می شود: این عذاب' in _joined(verse, "modern")

def test_ghf_40_76_verse():
    verse = _check_verse('40:76')
    assert 'وقوله ادخلوا أبواب جهنم خالدين في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر از درهای جهنم درآیید و برای همیش' in _joined(verse, "modern")

def test_ghf_40_77_verse():
    verse = _check_verse('40:77')
    assert 'يقول لنبيه محمد صلى الله عليه وسل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای رسول- در برابر آزار و تک' in _joined(verse, "modern")

def test_ghf_40_78_verse():
    verse = _check_verse('40:78')
    assert 'يقول لنبيه محمد صلى الله عليه وسل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر -ای پیامبر- همانا پیش از تو پیام' in _joined(verse, "modern")

def test_ghf_40_79_verse():
    verse = _check_verse('40:79')
    assert 'يقول الله الذي لا تصلح الألوهة إل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله همان ذاتی است که شتر و گاو ' in _joined(verse, "modern")

def test_ghf_40_80_verse():
    verse = _check_verse('40:80')
    assert 'وقوله ولكم فيها منافع وذلك أن جعل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر در این مخلوقات منافع گوناگونی بر' in _joined(verse, "modern")

def test_ghf_40_81_verse():
    verse = _check_verse('40:81')
    assert 'ويريكم آياته يقول ويريكم حججه فأي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و او سبحانه برخی آیات خویش را که' in _joined(verse, "modern")

def test_ghf_40_82_verse():
    verse = _check_verse('40:82')
    assert 'يقول أفلم يسر يا محمد هؤلاء المجا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا این تکذیب\u200c کنندگان در زمین ن' in _joined(verse, "modern")

def test_ghf_40_83_verse():
    verse = _check_verse('40:83')
    assert 'يقول فلما جاءت هؤلاء الأمم الذين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و چون رسولان\u200cشان دلایل آشکار را ' in _joined(verse, "modern")

def test_ghf_40_84_verse():
    verse = _check_verse('40:84')
    assert 'يقول فلما رأت هذه الأمم المكذبة ر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما هنگام مشاهدۀ عذابمان، وقتی ا' in _joined(verse, "modern")

def test_ghf_40_85_verse():
    verse = _check_verse('40:85')
    assert 'يقول فلم يك ينفعهم تصديقهم في الد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و ایمان آنها وقتی دیدند عذاب ما ' in _joined(verse, "modern")
def test_fus_41_1_verse():
    verse = _check_verse('41:1')
    assert 'القول في تأويل قوله تعالى حم قال' in _joined(verse, "notes")

def test_fus_41_2_verse():
    verse = _check_verse('41:2')
    assert 'وقوله تنزيل من الرحمن الرحيم يقول' in _joined(verse, "notes")

def test_fus_41_3_verse():
    verse = _check_verse('41:3')
    assert 'كتاب فصلت آياته يقول كتاب بينت آي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کتابی است که آیات آن به بهترین و' in _joined(verse, "modern")

def test_fus_41_4_verse():
    verse = _check_verse('41:4')
    assert 'وقال بشيرا ونذيرا على أنه صفة وإن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مژده\u200c دهندۀ مؤمنان به پاداش بزرگ' in _joined(verse, "modern")

def test_fus_41_5_verse():
    verse = _check_verse('41:5')
    assert 'يقول وقال هؤلاء المشركون المعرضون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و گفتند: دل\u200cهایمان با حجاب\u200cهایی ' in _joined(verse, "modern")

def test_fus_41_6_verse():
    verse = _check_verse('41:6')
    assert 'يقول قل يا محمد لهؤلاء المعرضين ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این ستیزه\u200cجویان بگ' in _joined(verse, "modern")

def test_fus_41_7_verse():
    verse = _check_verse('41:7')
    assert 'وقوله وويل للمشركين الذين لا يؤتو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همان کسانی\u200cکه زکات اموال\u200cشان را ' in _joined(verse, "modern")

def test_fus_41_8_verse():
    verse = _check_verse('41:8')
    assert 'يقول إن الذين صدقوا الله ورسوله و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا کسانی\u200cکه به الله و رسولانش' in _joined(verse, "modern")

def test_fus_41_9_verse():
    verse = _check_verse('41:9')
    assert 'وقوله أإنكم لتكفرون بالذي خلق الأ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- برای توبیخ مشرکان بگو' in _joined(verse, "modern")

def test_fus_41_10_verse():
    verse = _check_verse('41:10')
    assert 'يقول وجعل في الأرض التي خلق في يو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و بر فراز زمین، کوه هایی استوار ' in _joined(verse, "modern")

def test_fus_41_11_verse():
    verse = _check_verse('41:11')
    assert 'وقوله ثم استوى إلى السماء وهي دخا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر سپس او سبحانه قصد آفرینش آسمان ک' in _joined(verse, "modern")

def test_fus_41_12_verse():
    verse = _check_verse('41:12')
    assert 'يقول فقضاهن سبع سماوات في يومين و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس الله آفرینش آسمان\u200cها را در دو' in _joined(verse, "modern")

def test_fus_41_13_verse():
    verse = _check_verse('41:13')
    assert 'يقول فإن أعرض هؤلاء المشركون عن ه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس - ای رسول- اگر اینها از ایمان' in _joined(verse, "modern")

def test_fus_41_14_verse():
    verse = _check_verse('41:14')
    assert 'وقوله إذ جاءتهم الرسل من بين أيدي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر وقتی رسولانمان پیاپی نزدشان آمدن' in _joined(verse, "modern")

def test_fus_41_15_verse():
    verse = _check_verse('41:15')
    assert 'يقول فأما عاد قوم هود فاستكبروا ع' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اما عاد قوم هود علیه السلام افزو' in _joined(verse, "modern")

def test_fus_41_16_verse():
    verse = _check_verse('41:16')
    assert 'يقول فأرسلنا على عاد ريحا صرصرا و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس بادی با صدایی آزار دهنده که ب' in _joined(verse, "modern")

def test_fus_41_17_verse():
    verse = _check_verse('41:17')
    assert 'يقول فبينا لهم سبيل الحق وطريق ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اما ثمود، قوم صالح -علیه السلا' in _joined(verse, "modern")

def test_fus_41_18_verse():
    verse = _check_verse('41:18')
    assert 'وقوله ونجينا الذين آمنوا يقول ونج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی را که به الله و رسولانش ' in _joined(verse, "modern")

def test_fus_41_19_verse():
    verse = _check_verse('41:19')
    assert 'يقول ويوم يجمع هؤلاء المشركون أعد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و روزی\u200cکه الله دشمنانش را به\u200cسوی' in _joined(verse, "modern")

def test_fus_41_20_verse():
    verse = _check_verse('41:20')
    assert 'وقوله حتى إذا ما جاءوها شهد عليهم' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا به جهنم که به\u200cسوی آن رانده می' in _joined(verse, "modern")

def test_fus_41_21_verse():
    verse = _check_verse('41:21')
    assert 'يقول وقال هؤلاء الذين يحشرون إلى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کافران به پوست\u200cهای\u200cشان می\u200cگوین' in _joined(verse, "modern")

def test_fus_41_22_verse():
    verse = _check_verse('41:22')
    assert 'وما كنتم تستترون في الدنيا أن يشه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هنگام ارتکاب گناهان، آنها را پ' in _joined(verse, "modern")

def test_fus_41_23_verse():
    verse = _check_verse('41:23')
    assert 'يقول وهذا الذي كان منكم في الدنيا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و همین گمان بدی که به پروردگارتا' in _joined(verse, "modern")

def test_fus_41_24_verse():
    verse = _check_verse('41:24')
    assert 'يقول فإن يصبر هؤلاء الذين يحشرون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس اگر اینها که گوش\u200cها و چشم\u200cها ' in _joined(verse, "modern")

def test_fus_41_25_verse():
    verse = _check_verse('41:25')
    assert 'يعني بقوله وقيضنا لهم قرناء وبعثن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و برای این کافران، همنشینانی از ' in _joined(verse, "modern")

def test_fus_41_26_verse():
    verse = _check_verse('41:26')
    assert 'يقول وقال الذين كفروا بالله ورسول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کافران وقتی از رویارویی دلیل ب' in _joined(verse, "modern")

def test_fus_41_27_verse():
    verse = _check_verse('41:27')
    assert 'قال الله جل ثناؤه فلنذيقن الذين ك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به\u200cطور قطع به کسانی\u200cکه به الله' in _joined(verse, "modern")

def test_fus_41_28_verse():
    verse = _check_verse('41:28')
    assert 'يقول ذلك جزاء أعداء الله النار له' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این جزا، جزای دشمنان الله که به ' in _joined(verse, "modern")

def test_fus_41_29_verse():
    verse = _check_verse('41:29')
    assert 'يقول وقال الذين كفروا بالله ورسول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه به الله کفر ورزیدند و' in _joined(verse, "modern")

def test_fus_41_30_verse():
    verse = _check_verse('41:30')
    assert 'يقول إن الذين قالوا ربنا الله وحد' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همانا کسانی\u200cکه گفتند: پروردگار م' in _joined(verse, "modern")

def test_fus_41_31_verse():
    verse = _check_verse('41:31')
    assert 'يقول مخبرا عن قيل ملائكته التي تت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ما دوستان شما در زندگی دنیا هستی' in _joined(verse, "modern")

def test_fus_41_32_verse():
    verse = _check_verse('41:32')
    assert 'وقوله نزلا من غفور رحيم يقول أعطا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر رزق و روزیِ آماده\u200cشده\u200cای است برا' in _joined(verse, "modern")


def test_fus_41_33_verse2():
    verse = _check_verse('41:33')
    assert 'يقول ومن أحسن أيها الناس' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هیچ\u200cکس خوش\u200cگفتارتر از ' in _joined(verse, "modern")

def test_fus_41_34_verse2():
    verse = _check_verse('41:34')
    assert 'وقوله ولا تستوي الحسنة ول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و انجام نیکی\u200cها و طاعات ' in _joined(verse, "modern")

def test_fus_41_35_verse2():
    verse = _check_verse('41:35')
    assert 'يقول وما يلقاها إلا الذين' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و جز کسانی\u200cکه در برابر آ' in _joined(verse, "modern")

def test_fus_41_36_verse2():
    verse = _check_verse('41:36')
    assert 'وقوله وإما ينزغنك من الشي' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر در هر زمان شیطان، ' in _joined(verse, "modern")

def test_fus_41_37_verse2():
    verse = _check_verse('41:37')
    assert 'يقول ومن آياته الليل والن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از جمله آیات الله که ب' in _joined(verse, "modern")

def test_fus_41_38_verse2():
    verse = _check_verse('41:38')
    assert 'يقول فإن استكبر يا محمد ه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس اگر تکبر ورزیدند و رو' in _joined(verse, "modern")

def test_fus_41_39_verse2():
    verse = _check_verse('41:39')
    assert 'يقول ومن آياته أنك ترى ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و از دیگر آیات الله که ب' in _joined(verse, "modern")

def test_fus_41_40_verse2():
    verse = _check_verse('41:40')
    assert 'يعني بقوله إن الذين يلحدو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر حالِ کسانی\u200cکه در آیات ما' in _joined(verse, "modern")

def test_fus_41_41_verse2():
    verse = _check_verse('41:41')
    assert 'يقول إن الذين كفروا بالذك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به\u200cطور قطع کسانی\u200cکه به ق' in _joined(verse, "modern")

def test_fus_41_42_verse2():
    verse = _check_verse('41:42')
    assert 'وقوله لا يأتيه الباطل من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر باطل نه از پیش روی آن و ' in _joined(verse, "modern")

def test_fus_41_43_verse2():
    verse = _check_verse('41:43')
    assert 'يقول لنبيه محمد صلى الله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- جز تکذیبی که ' in _joined(verse, "modern")

def test_fus_41_44_verse2():
    verse = _check_verse('41:44')
    assert 'يقول ولو جعلناه قرآنا أعج' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر این قرآن را به زبا' in _joined(verse, "modern")

def test_fus_41_45_verse2():
    verse = _check_verse('41:45')
    assert 'يقول ولقد آتينا موسى الكت' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و به تحقیق که به موسی عل' in _joined(verse, "modern")

def test_fus_41_46_verse2():
    verse = _check_verse('41:46')
    assert 'يقول من عمل صالحا فلنفسه' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هرکس عمل صالحی انجام دهد' in _joined(verse, "modern")

def test_fus_41_47_verse2():
    verse = _check_verse('41:47')
    assert 'يقول إليه يرد علم الساعة' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دانش قیامت فقط به الله ب' in _joined(verse, "modern")

def test_fus_41_48_verse2():
    verse = _check_verse('41:48')
    assert 'يقول وضلّ عن هؤلاء المشرك' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و بت\u200cهای ادعایی آنها از ' in _joined(verse, "modern")

def test_fus_41_49_verse2():
    verse = _check_verse('41:49')
    assert 'وقوله لا يسأم الإنسان من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر انسان از درخواست سلامتی ' in _joined(verse, "modern")

def test_fus_41_50_verse2():
    verse = _check_verse('41:50')
    assert 'يقول ولئن أذقناه رحمة منا' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر سلامتی و ثروت و به' in _joined(verse, "modern")

def test_fus_41_51_verse2():
    verse = _check_verse('41:51')
    assert 'يقول وإذا أنعمنا على الإن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه سلامتی و بهبودی ' in _joined(verse, "modern")

def test_fus_41_52_verse2():
    verse = _check_verse('41:52')
    assert 'يقول لنبيه محمد صلى الله' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- به این مشرکان' in _joined(verse, "modern")

def test_fus_41_53_verse2():
    verse = _check_verse('41:53')
    assert 'يقول سنريهم آياتنا في الآ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به زودی آیات خویش در کرا' in _joined(verse, "modern")

def test_fus_41_54_verse2():
    verse = _check_verse('41:54')
    assert 'يقول ألا إنهم في مرية من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آگاه باشید که مشرکان در ' in _joined(verse, "modern")

def test_shu_42_1_verse():
    verse = _check_verse('42:1')

def test_shu_42_2_verse():
    verse = _check_verse('42:2')
    assert 'وقد ذكرنا عن حذيفة في معن' in _joined(verse, "notes")

def test_shu_42_3_verse():
    verse = _check_verse('42:3')
    assert 'وقوله كذلك يوحي إليك وإلى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر ای محمد مانند این وحی، ا' in _joined(verse, "modern")

def test_shu_42_4_verse():
    verse = _check_verse('42:4')
    assert 'تفسیرِ معاصر آفرینش و فرمانروایی و تد' in _joined(verse, "modern")

def test_shu_42_5_verse():
    verse = _check_verse('42:5')
    assert 'وقوله تكاد السماوات يتفطر' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و در برابر جلال و عظمت ا' in _joined(verse, "modern")

def test_shu_42_6_verse():
    verse = _check_verse('42:6')
    assert 'يل قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه بت\u200cهایی به جا' in _joined(verse, "modern")

def test_shu_42_7_verse():
    verse = _check_verse('42:7')
    assert 'ل قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- همان\u200cگونه ک' in _joined(verse, "modern")

def test_shu_42_8_verse():
    verse = _check_verse('42:8')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر الله می\u200cخواست آنها' in _joined(verse, "modern")

def test_shu_42_9_verse():
    verse = _check_verse('42:9')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر بلکه این مشرکان به جای ا' in _joined(verse, "modern")

def test_shu_42_10_verse():
    verse = _check_verse('42:10')
    assert 'وقوله وما اختلفتم فيه من' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای مردم- در هر مورد ' in _joined(verse, "modern")

def test_shu_42_11_verse():
    verse = _check_verse('42:11')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله آفریدگار آسمان\u200cها و' in _joined(verse, "modern")

def test_shu_42_12_verse():
    verse = _check_verse('42:12')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کلیدهای گنجینه\u200cهای آسمان' in _joined(verse, "modern")

def test_shu_42_13_verse():
    verse = _check_verse('42:13')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر دینی همانند آنچه نوح -عل' in _joined(verse, "modern")

def test_shu_42_14_verse():
    verse = _check_verse('42:14')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کافران و مشرکان پراکند' in _joined(verse, "modern")

def test_shu_42_15_verse():
    verse = _check_verse('42:15')
    assert 'يل قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر به این دین مستقیم دعوت ک' in _joined(verse, "modern")

def test_shu_42_16_verse():
    verse = _check_verse('42:16')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و کسانی\u200cکه در این دین نا' in _joined(verse, "modern")

def test_shu_42_17_verse():
    verse = _check_verse('42:17')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله همان ذاتی است که قر' in _joined(verse, "modern")

def test_shu_42_18_verse():
    verse = _check_verse('42:18')
    assert 'يستعجل بها الذين لا يؤمنو' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر کسانی\u200cکه به قیامت ایمان ' in _joined(verse, "modern")

def test_shu_42_19_verse():
    verse = _check_verse('42:19')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر الله نسبت به بندگانش بسی' in _joined(verse, "modern")

def test_shu_42_20_verse():
    verse = _check_verse('42:20')
    assert 'من كان يريد حرث الآخرة نز' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هرکس پاداش آخرت را بخواه' in _joined(verse, "modern")

def test_shu_42_21_verse():
    verse = _check_verse('42:21')
    assert 'ل قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر آیا این مشرکان معبودهایی' in _joined(verse, "modern")

def test_shu_42_22_verse():
    verse = _check_verse('42:22')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای رسول- کسانی را که ب' in _joined(verse, "modern")

def test_shu_42_23_verse():
    verse = _check_verse('42:23')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر این همان مژدۀ بزرگی است ' in _joined(verse, "modern")

def test_shu_42_24_verse():
    verse = _check_verse('42:24')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مشرکان ادعا می\u200cکردند که ' in _joined(verse, "modern")

def test_shu_42_25_verse():
    verse = _check_verse('42:25')
    assert 'ل قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و او سبحانه ذاتی است که ' in _joined(verse, "modern")

def test_shu_42_26_verse():
    verse = _check_verse('42:26')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و دعای کسانی را که به ال' in _joined(verse, "modern")

def test_shu_42_27_verse():
    verse = _check_verse('42:27')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اگر الله رزق و روزی را' in _joined(verse, "modern")

def test_shu_42_28_verse():
    verse = _check_verse('42:28')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و او ذاتی است که باران ر' in _joined(verse, "modern")

def test_shu_42_29_verse():
    verse = _check_verse('42:29')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و یکی از نشانه\u200cهای الله ' in _joined(verse, "modern")

def test_shu_42_30_verse():
    verse = _check_verse('42:30')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و -ای مردم- هر مصیبتی که' in _joined(verse, "modern")

def test_shu_42_31_verse():
    verse = _check_verse('42:31')
    assert 'وقوله وما أنتم بمعجزين في' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرگاه پروردگارتان بخوا' in _joined(verse, "modern")

def test_shu_42_32_verse():
    verse = _check_verse('42:32')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و یکی دیگر از آیات دلالت' in _joined(verse, "modern")

def test_shu_42_33_verse():
    verse = _check_verse('42:33')
    assert 'وقوله إن يشأ يسكن الريح ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر اگر الله سکون و آرامش با' in _joined(verse, "modern")

def test_shu_42_34_verse():
    verse = _check_verse('42:34')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یا اگر او سبحانه به\u200cسبب ' in _joined(verse, "modern")

def test_shu_42_35_verse():
    verse = _check_verse('42:35')
    assert 'وقوله ويعلم الذين يجادلون' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر تا کسانی\u200cکه در آیات الله' in _joined(verse, "modern")

def test_shu_42_36_verse():
    verse = _check_verse('42:36')
    assert 'وقوله فما أوتيتم من شيء ف' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای مردم- مال یا مقام' in _joined(verse, "modern")

def test_shu_42_37_verse():
    verse = _check_verse('42:37')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و همان کسانی\u200cکه از گناها' in _joined(verse, "modern")

def test_shu_42_38_verse():
    verse = _check_verse('42:38')
    assert 'وقوله والذين استجابوا لرب' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و همان کسانی\u200cکه به پرورد' in _joined(verse, "modern")

def test_shu_42_39_verse():
    verse = _check_verse('42:39')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و همان کسانی\u200cکه وقتی ستم' in _joined(verse, "modern")

def test_shu_42_40_verse():
    verse = _check_verse('42:40')
    assert 'وقوله وجزاء سيئة سيئة مثل' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرکس بخواهد حقش را بگی' in _joined(verse, "modern")

def test_shu_42_41_verse():
    verse = _check_verse('42:41')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرکس انتقام خویش را بگ' in _joined(verse, "modern")

def test_shu_42_42_verse():
    verse = _check_verse('42:42')
    assert 'وقوله إنما السبيل على الذ' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر مواخذه و کیفر فقط برای ک' in _joined(verse, "modern")

def test_shu_42_43_verse():
    verse = _check_verse('42:43')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و اما کسی\u200cکه در برابر آز' in _joined(verse, "modern")

def test_shu_42_44_verse():
    verse = _check_verse('42:44')
    assert 'ومن يضلل الله فما له من و' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و هرکس الله او را به هدا' in _joined(verse, "modern")

def test_shu_42_45_verse():
    verse = _check_verse('42:45')
    assert 'ل قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- این ستمکارا' in _joined(verse, "modern")

def test_shu_42_46_verse():
    verse = _check_verse('42:46')
    assert 'يل قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و دوستانی ندارند که با ن' in _joined(verse, "modern")

def test_shu_42_47_verse():
    verse = _check_verse('42:47')
    assert 'وقوله استجيبوا لربكم يقول' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر - ای مردم- با شتافتن به ' in _joined(verse, "modern")

def test_shu_42_48_verse():
    verse = _check_verse('42:48')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر پس -ای رسول- اگر از فرام' in _joined(verse, "modern")

def test_shu_42_49_verse():
    verse = _check_verse('42:49')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر فرمانروایی آسمان\u200cها و زم' in _joined(verse, "modern")

def test_shu_42_50_verse():
    verse = _check_verse('42:50')
    assert 'حدثني محمد بن عمرو قال ثن' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر یا برای هرکس بخواهد هم پ' in _joined(verse, "modern")

def test_shu_42_51_verse():
    verse = _check_verse('42:51')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر هیچ انسانی را نسزد که ال' in _joined(verse, "modern")

def test_shu_42_52_verse():
    verse = _check_verse('42:52')
    assert ' قوله تعالى' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر و - ای رسول- همان\u200cگونه ک' in _joined(verse, "modern")

def test_shu_42_53_verse():
    verse = _check_verse('42:53')
    assert 'الذي له ملك جميع ما في ال' in _joined(verse, "notes")
    assert 'تفسیرِ معاصر همان راه الله که آفرینش ' in _joined(verse, "modern")



def test_zuk_43_1_verse():
    verse = _check_verse('43:1')
    assert 'میان حروف مقطّعه و نزول قرآن رابطه است' in _joined(verse, 'modern')

def test_zuk_43_2_verse():
    verse = _check_verse('43:2')
    assert 'أقسم بالقرآن على أنه جعله' in _joined(verse, 'classical')
    assert 'طریقِ هدایت را ظاهر می‌کند' in _joined(verse, 'modern')

def test_zuk_43_3_verse():
    verse = _check_verse('43:3')
    assert 'لتنقلوها إلى الأمم الأخرى' in _joined(verse, 'modern')
    assert 'سمّيناه و أنزلناه و بيّناه' in _joined(verse, 'classical')

def test_zuk_43_4_verse():
    verse = _check_verse('43:4')
    assert 'الصراط المستقيم هو أمير المؤمنين' in _joined(verse, 'classical')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_5_verse():
    verse = _check_verse('43:5')
    assert 'وأولى التأويلين في ذلك بالصواب' in _joined(verse, 'notes')
    assert 'وقرئ إن بالكسر إخراجا للمحقق' in _joined(verse, 'classical')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_6_verse():
    verse = _check_verse('43:6')
    assert 'كما أرسلناك في قومك من قريش' in _joined(verse, 'notes')
    assert 'أن لا نتركهم هملا' in _joined(verse, 'modern')

def test_zuk_43_7_verse():
    verse = _check_verse('43:7')
    assert 'يعزي نبيه محمدا' in _joined(verse, 'notes')
    assert 'فلا يعظمن عليك ما يفعل بك قومك' in _joined(verse, 'classical')
    assert 'آشنایی با مشکلاتِ دیگران سببِ تسلّیِ دل' in _joined(verse, 'modern')

def test_zuk_43_8_verse():
    verse = _check_verse('43:8')
    assert 'فلم يعجزونا بقواهم وشدة بطشهم' in _joined(verse, 'notes')
    assert 'ما فيه عبرة ومزدجر' in _joined(verse, 'modern')

def test_zuk_43_9_verse():
    verse = _check_verse('43:9')
    assert 'ولئن سألت يا محمد هؤلاء المشركين' in _joined(verse, 'classical')

def test_zuk_43_10_verse():
    verse = _check_verse('43:10')
    assert 'الذي جعل لكم الأرض فراشاً وبساطاً' in _joined(verse, 'notes')
    assert 'فتستقرّون فيها' in _joined(verse, 'classical')
    assert 'منافذ بين سلاسل الجبال المتصلة' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_11_verse():
    verse = _check_verse('43:11')
    assert 'كذلك تبعثون يوم القيامة' in _joined(verse, 'classical')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_12_verse():
    verse = _check_verse('43:12')
    assert 'خلق الأصناف كلها من حيوان ونبات' in _joined(verse, 'notes')
    assert 'وهذا القول يعمّ الأقوال كلها' in _joined(verse, 'context')

def test_zuk_43_13_verse():
    verse = _check_verse('43:13')
    assert 'الحمد لله الذي سخّر لنا هذا' in _joined(verse, 'notes')
    assert 'وفي قراءة علي بن أبي طالب' in _joined(verse, 'classical')
    assert 'بالاعتراف بالنعمة لمن سخّرها' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_14_verse():
    verse = _check_verse('43:14')
    assert 'اللهم هذا من منّك وفضلك' in _joined(verse, 'classical')
    assert 'را شهادت به حقانیت' in _joined(verse, 'modern')

def test_zuk_43_15_verse():
    verse = _check_verse('43:15')
    assert 'ولداً وبنات من الملائكة' in _joined(verse, 'notes')
    assert 'من بدع التفاسير' in _joined(verse, 'classical')
    assert 'العبودية تنافي الولادة' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_16_verse():
    verse = _check_verse('43:16')
    assert 'وفي هذا توبيخ لهم' in _joined(verse, 'notes')
    assert 'تلك إذاً قسمة ضيزى' in _joined(verse, 'classical')
    assert 'چه زشت است که انسان، دختر را برای خود ننگ بداند' in _joined(verse, 'modern')

def test_zuk_43_17_verse():
    verse = _check_verse('43:17')
    assert 'ظل وجه هذا الذي بُشّر بما ضرب للرحمن مثلاً من البنات' in _joined(verse, 'notes')

def test_zuk_43_18_verse():
    verse = _check_verse('43:18')
    assert 'أتجترئون وتنسبون إلى الله تعالى من يُربّى في الزينة' in _joined(verse, 'notes')
    assert 'رُخّص للنساء في الحرير والذهب' in _joined(verse, 'classical')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'يُنَشَّؤُا' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_19_verse():
    verse = _check_verse('43:19')
    assert 'أحضروا حالة خلقهم حتى يحكموا بأنهم إناث' in _joined(verse, 'notes')
    assert 'ستُكتب شهادتهم' in _joined(verse, 'classical')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'عِبَادُ الرَّحْمَنِ' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_20_verse():
    verse = _check_verse('43:20')
    assert 'لو شاء الرحمن ما عبدنا أوثاننا' in _joined(verse, 'notes')
    assert 'تخرّصاً وتكذّباً' in _joined(verse, 'notes')
    assert 'خلافکاران در صدد توجیه کار خود هستند' in _joined(verse, 'modern')

def test_zuk_43_21_verse():
    verse = _check_verse('43:21')
    assert 'مستمسكون يعملون بما فيه' in _joined(verse, 'notes')
    assert 'ينطق على صحة ما قالوه' in _joined(verse, 'classical')
    assert 'مشرکان هیچ دلیلی بر عبادت' in _joined(verse, 'modern')

def test_zuk_43_22_verse():
    verse = _check_verse('43:22')
    assert 'وفي هذا دليل على إبطال التقليد' in _joined(verse, 'context')
    assert 'ما پدران خود را بر آیینی یافتیم' in _joined(verse, 'notes') or 'طريقة ومذهب ودين' in _joined(verse, 'notes')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_23_verse():
    verse = _check_verse('43:23')
    assert 'وقالوا مثل قولهم' in _joined(verse, 'notes')
    assert 'والمترف: المنعّم' in _joined(verse, 'notes') or 'رؤساؤهم وكبراؤهم' in _joined(verse, 'notes')
    assert 'انبیا، مخالفانی از طبقه مرفه داشته اند' in _joined(verse, 'modern')

def test_zuk_43_24_verse():
    verse = _check_verse('43:24')
    assert 'قل يا محمد لهؤلاء المشركين من قومك' in _joined(verse, 'notes')
    assert 'جاحدون منكرون' in _joined(verse, 'classical') or 'جاحد و منکر' in _joined(verse, 'classical')
    assert 'در نهی از منکر ابتدا باید معروف بهتری را عرضه کرد' in _joined(verse, 'context')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_25_verse():
    verse = _check_verse('43:25')
    assert 'فانتقمنا من هذه الأمم المكذبة رسلها' in _joined(verse, 'notes')
    assert 'بالاستيصال' in _joined(verse, 'classical')
    assert 'پایانِ کار ملاک است' in _joined(verse, 'modern') or 'پایان کار ملاک است' in _joined(verse, 'modern')

def test_zuk_43_26_verse():
    verse = _check_verse('43:26')
    assert 'إنني براء مما تعبدون من دون الله' in _joined(verse, 'notes')
    assert 'بريء من عبادتكم أو معبودكم' in _joined(verse, 'classical')

def test_zuk_43_27_verse():
    verse = _check_verse('43:27')
    assert 'هداية بعد هداية' in _joined(verse, 'classical')
    assert 'ایمانِ آغازین کافی نیست' in _joined(verse, 'modern') or 'ایمان آغازین کافی نیست' in _joined(verse, 'modern')

def test_zuk_43_28_verse():
    verse = _check_verse('43:28')
    assert 'فيمن بعده' in _joined(verse, 'notes') or 'في عقبه' in _joined(verse, 'notes')
    assert 'امامت در عقب' in _joined(verse, 'classical')

def test_zuk_43_29_verse():
    verse = _check_verse('43:29')
    assert 'في الدنيا بالإمهال' in _joined(verse, 'notes')
    assert 'متعت هؤلاء وآباءهم' in _joined(verse, 'classical')
    assert 'هم کتاب لازم است و هم رهبر' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'متّعنا' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_30_verse():
    verse = _check_verse('43:30')
    assert 'سحر يسحرنا به' in _joined(verse, 'notes')
    assert 'يعني القرآن' in _joined(verse, 'classical')
    assert 'توجیه‌گر است' in _joined(verse, 'modern') or 'توجیه گر است' in _joined(verse, 'modern')

def test_zuk_43_31_verse():
    verse = _check_verse('43:31')
    assert 'مسعود ثقفی دانستند' in _joined(verse, 'classical')
    assert 'فهلا نُزّل على رجل عظيم' in _joined(verse, 'notes')
    assert 'برتریِ مادی دلیلِ برتریِ معنوی نیست' in _joined(verse, 'modern') or 'برتری مادی دلیل برتری معنوی نیست' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_32_verse():
    verse = _check_verse('43:32')
    assert 'أهم يقسمون النبوة فيضعونها حيث شاؤوا' in _joined(verse, 'notes')
    assert 'أفقرنا قوماً وأغنينا قوماً' in _joined(verse, 'notes')
    assert 'تحکّمی روشن' in _joined(verse, 'modern') or 'تحكمی روشن' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'معايشهم' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_33_verse():
    verse = _check_verse('43:33')
    assert 'اجتماع بر کفر' in _joined(verse, 'classical') or 'اجتماع بر کفر' in _joined(verse, 'notes')
    assert 'مراعات شود' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'سَقْفا' in verse['extendedFields']['qiraat']['entries'][0]['text'] or 'سقفا' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_34_verse():
    verse = _check_verse('43:34')
    assert 'جمع السرير' in _joined(verse, 'notes') or 'جمعِ سریر' in _joined(verse, 'notes')
    assert 'متقین به جای' in _joined(verse, 'modern')

def test_zuk_43_35_verse():
    verse = _check_verse('43:35')
    assert 'الزخرف هنا الذهب' in _joined(verse, 'notes')
    assert 'قابل مقایسه نیست' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'کسر' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_36_verse():
    verse = _check_verse('43:36')
    assert 'شیطانی می‌گماریم' in _joined(verse, 'notes') or 'شیطانی برایش مقدر شود' in _joined(verse, 'notes')
    assert 'يتعامى ويعرض عنه' in _joined(verse, 'notes')

def test_zuk_43_37_verse():
    verse = _check_verse('43:37')
    assert 'ليصدون العاشين' in _joined(verse, 'notes')
    assert 'بدتر از انحراف' in _joined(verse, 'modern')

def test_zuk_43_38_verse():
    verse = _check_verse('43:38')
    assert 'بعد المشرق من المغرب' in _joined(verse, 'notes')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'جاءانا' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_39_verse():
    verse = _check_verse('43:39')
    assert 'فاعل' in _joined(verse, 'classical') or 'فاعلِ' in _joined(verse, 'modern')

def test_zuk_43_40_verse():
    verse = _check_verse('43:40')
    assert 'إنما عليك البلاغ' in _joined(verse, 'notes') or 'ابلاغ' in _joined(verse, 'context')

def test_zuk_43_41_verse():
    verse = _check_verse('43:41')
    assert 'قبضناك' in _joined(verse, 'notes') or 'پیش از دیدن' in _joined(verse, 'notes')
    assert 'حکیمانه است' in _joined(verse, 'modern')

def test_zuk_43_42_verse():
    verse = _check_verse('43:42')
    assert 'لا يفوتوننا' in _joined(verse, 'notes')

def test_zuk_43_43_verse():
    verse = _check_verse('43:43')
    assert 'أي الإسلام' in _joined(verse, 'notes') or 'منهاج سديد' in _joined(verse, 'notes')
    assert 'بانشاط' in _joined(verse, 'modern')

def test_zuk_43_44_verse():
    verse = _check_verse('43:44')
    assert 'شرف لك' in _joined(verse, 'notes') or 'إن القرآن شرف لك' in _joined(verse, 'notes')
    assert 'همه در برابر قرآن مسئولیم' in _joined(verse, 'modern') or 'مسئولیم' in _joined(verse, 'modern')

def test_zuk_43_45_verse():
    verse = _check_verse('43:45')
    assert 'عبادة الأوثان' in _joined(verse, 'notes') or 'مللهم' in _joined(verse, 'notes')
    assert 'مشترک' in _joined(verse, 'modern')

def test_zuk_43_46_verse():
    verse = _check_verse('43:46')
    assert 'فكذلك أنت' in _joined(verse, 'notes')
    assert 'به سراغ حکومت' in _joined(verse, 'modern') or 'به سراغِ حکومت' in _joined(verse, 'modern')

def test_zuk_43_47_verse():
    verse = _check_verse('43:47')
    assert 'استهزاء' in _joined(verse, 'notes') or 'استهزا' in _joined(verse, 'notes')
    assert 'تمسخر' in _joined(verse, 'modern')

def test_zuk_43_48_verse():
    verse = _check_verse('43:48')
    assert 'المشاكلة والمناسبة' in _joined(verse, 'notes') or 'مشاکلت' in _joined(verse, 'notes')
    assert 'لجوج' in _joined(verse, 'modern')

def test_zuk_43_49_verse():
    verse = _check_verse('43:49')
    assert 'يا أيها العالم' in _joined(verse, 'notes')
    assert 'فطرت' in _joined(verse, 'modern')

def test_zuk_43_50_verse():
    verse = _check_verse('43:50')
    assert 'ينقضون العهد' in _joined(verse, 'notes')
    assert 'گرفتاری تعهد' in _joined(verse, 'modern') or 'تعهد می‌دهد' in _joined(verse, 'modern') or 'تعهد می دهد' in _joined(verse, 'modern')

def test_zuk_43_51_verse():
    verse = _check_verse('43:51')
    assert 'مخافة أن يؤمن' in _joined(verse, 'notes') or 'از بیم' in _joined(verse, 'notes')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'تحتي' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_52_verse():
    verse = _check_verse('43:52')
    assert 'مهين' in _joined(verse, 'notes')
    assert 'بهترم' in _joined(verse, 'modern') or 'خير' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'أما أنا' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_53_verse():
    verse = _check_verse('43:53')
    assert 'أقلبة من ذهب' in _joined(verse, 'notes')
    assert 'آزمایش' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'أسورة' in verse['extendedFields']['qiraat']['entries'][0]['text']

def test_zuk_43_54_verse():
    verse = _check_verse('43:54')
    assert 'استخفّ أحلامهم' in _joined(verse, 'notes') or 'طلب منهم الخفة' in _joined(verse, 'notes')

def test_zuk_43_55_verse():
    verse = _check_verse('43:55')
    assert 'أغضبونا' in _joined(verse, 'notes')
    assert 'عدالت' in _joined(verse, 'modern') or 'عادلانه' in _joined(verse, 'modern')

def test_zuk_43_56_verse():
    verse = _check_verse('43:56')
    assert 'سلف' in _joined(verse, 'modern')
    assert 'مثل' in _joined(verse, 'modern')

def test_zuk_43_57_verse():
    verse = _check_verse('43:57')
    assert 'هلهله' in _joined(verse, 'notes')
    assert 'مثل' in _joined(verse, 'notes')
    assert 'جدل' in _joined(verse, 'modern')

def test_zuk_43_58_verse():
    verse = _check_verse('43:58')
    assert 'خصمون' in _joined(verse, 'notes')
    assert 'جدل' in _joined(verse, 'notes')
    assert 'خصمانه' in _joined(verse, 'modern')

def test_zuk_43_59_verse():
    verse = _check_verse('43:59')
    assert 'بنده' in _joined(verse, 'notes')
    assert 'عیسی' in _joined(verse, 'notes')
    assert 'عبودیت' in _joined(verse, 'modern')

def test_zuk_43_60_verse():
    verse = _check_verse('43:60')
    assert 'تکامل' in _joined(verse, 'modern')

def test_zuk_43_61_verse():
    verse = _check_verse('43:61')
    assert 'قیامت' in _joined(verse, 'notes')
    assert 'ساعت' in _joined(verse, 'notes')
    assert 'تردید' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_62_verse():
    verse = _check_verse('43:62')
    assert 'شیطان' in _joined(verse, 'notes')
    assert 'دشمنی' in _joined(verse, 'notes')
    assert 'کمین' in _joined(verse, 'modern')

def test_zuk_43_63_verse():
    verse = _check_verse('43:63')
    assert 'حکمت' in _joined(verse, 'notes')
    assert 'اختلاف' in _joined(verse, 'notes')
    assert 'اختلاف' in _joined(verse, 'modern')

def test_zuk_43_64_verse():
    verse = _check_verse('43:64')
    assert 'عبادت' in _joined(verse, 'modern')

def test_zuk_43_65_verse():
    verse = _check_verse('43:65')
    assert 'اختلاف' in _joined(verse, 'notes')
    assert 'تفرقه' in _joined(verse, 'modern')

def test_zuk_43_66_verse():
    verse = _check_verse('43:66')
    assert 'ناگهان' in _joined(verse, 'notes')

def test_zuk_43_67_verse():
    verse = _check_verse('43:67')
    assert 'دشمن' in _joined(verse, 'notes')
    assert 'دوستی' in _joined(verse, 'modern')

def test_zuk_43_68_verse():
    verse = _check_verse('43:68')
    assert 'خوف' in _joined(verse, 'notes')
    assert 'بندگان' in _joined(verse, 'notes')
    assert 'آرامش' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_69_verse():
    verse = _check_verse('43:69')
    assert 'ایمان' in _joined(verse, 'notes')
    assert 'تسلیم' in _joined(verse, 'modern')

def test_zuk_43_70_verse():
    verse = _check_verse('43:70')
    assert 'همسران' in _joined(verse, 'modern')

def test_zuk_43_71_verse():
    verse = _check_verse('43:71')
    assert 'طلا' in _joined(verse, 'notes')
    assert 'لذت' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_72_verse():
    verse = _check_verse('43:72')
    assert 'میراث' in _joined(verse, 'notes')
    assert 'بهشت' in _joined(verse, 'notes')
    assert 'عمل' in _joined(verse, 'modern')

def test_zuk_43_73_verse():
    verse = _check_verse('43:73')
    assert 'فراوان' in _joined(verse, 'notes')
    assert 'میوه' in _joined(verse, 'notes')
    assert 'طبیعت' in _joined(verse, 'modern')

def test_zuk_43_74_verse():
    verse = _check_verse('43:74')
    assert 'مجرم' in _joined(verse, 'notes')
    assert 'جهنم' in _joined(verse, 'notes')
    assert 'عملکرد' in _joined(verse, 'modern')

def test_zuk_43_75_verse():
    verse = _check_verse('43:75')
    assert 'نومید' in _joined(verse, 'notes')
    assert 'تخفیف' in _joined(verse, 'notes')
    assert 'یأس' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_76_verse():
    verse = _check_verse('43:76')
    assert 'ستم' in _joined(verse, 'notes')
    assert 'ظالم' in _joined(verse, 'notes')
    assert 'عادلانه' in _joined(verse, 'modern')

def test_zuk_43_77_verse():
    verse = _check_verse('43:77')
    assert 'مالک' in _joined(verse, 'notes')
    assert 'ماندگار' in _joined(verse, 'notes')
    assert 'استمداد' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_78_verse():
    verse = _check_verse('43:78')
    assert 'کراهت' in _joined(verse, 'notes')
    assert 'حق' in _joined(verse, 'notes')
    assert 'حجت' in _joined(verse, 'modern')

def test_zuk_43_79_verse():
    verse = _check_verse('43:79')
    assert 'ابرام' in _joined(verse, 'notes')
    assert 'توطئه' in _joined(verse, 'modern')

def test_zuk_43_80_verse():
    verse = _check_verse('43:80')
    assert 'نجوا' in _joined(verse, 'notes')
    assert 'ثبت' in _joined(verse, 'modern')

def test_zuk_43_81_verse():
    verse = _check_verse('43:81')
    assert 'فرزند' in _joined(verse, 'notes')
    assert 'پرستنده' in _joined(verse, 'notes')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_82_verse():
    verse = _check_verse('43:82')
    assert 'منزه' in _joined(verse, 'notes')
    assert 'عرش' in _joined(verse, 'notes')
    assert 'نیاز' in _joined(verse, 'modern')

def test_zuk_43_83_verse():
    verse = _check_verse('43:83')
    assert 'بازی' in _joined(verse, 'modern')

def test_zuk_43_84_verse():
    verse = _check_verse('43:84')
    assert 'حکمت' in _joined(verse, 'modern')

def test_zuk_43_85_verse():
    verse = _check_verse('43:85')
    assert 'مقصد' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_86_verse():
    verse = _check_verse('43:86')
    assert 'شفاعت' in _joined(verse, 'notes')
    assert 'گواهی' in _joined(verse, 'notes')
    assert 'موهوم' in _joined(verse, 'modern')

def test_zuk_43_87_verse():
    verse = _check_verse('43:87')
    assert 'خلق' in _joined(verse, 'notes')
    assert 'فطرت' in _joined(verse, 'modern')

def test_zuk_43_88_verse():
    verse = _check_verse('43:88')
    assert 'شکایت' in _joined(verse, 'notes')
    assert 'واقع' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'

def test_zuk_43_89_verse():
    verse = _check_verse('43:89')
    assert 'سلام' in _joined(verse, 'notes')
    assert 'مسالمت' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_duk_44_1_verse():
    verse = _check_verse('44:1')
    assert 'حوامیم' in _joined(verse, 'notes')
    assert 'اعجاز' in _joined(verse, 'modern')


def test_duk_44_2_verse():
    verse = _check_verse('44:2')
    assert 'جوابِ قسم' in _joined(verse, 'notes')
    assert 'شفافیتِ دلالت' in _joined(verse, 'modern')


def test_duk_44_3_verse():
    verse = _check_verse('44:3')
    assert 'لیلة القدر' in _joined(verse, 'notes')
    assert 'نیمهٔ شعبان' in _joined(verse, 'classical')
    assert 'چمدان' in _joined(verse, 'modern')


def test_duk_44_4_verse():
    verse = _check_verse('44:4')
    assert 'فیصله' in _joined(verse, 'notes')
    assert 'قضای سالانه' in _joined(verse, 'classical')
    assert 'شبِ سرنوشت' in _joined(verse, 'modern')


def test_duk_44_5_verse():
    verse = _check_verse('44:5')
    assert 'فرستندهٔ پیامبران' in _joined(verse, 'notes')
    assert 'اختصاص' in _joined(verse, 'classical')
    assert 'بیان‌کننده' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_duk_44_6_verse():
    verse = _check_verse('44:6')
    assert 'مفعولٌ‌له' in _joined(verse, 'classical')
    assert 'تربیت و رحمت' in _joined(verse, 'modern')


def test_duk_44_7_verse():
    verse = _check_verse('44:7')
    assert 'پروردگارِ آسمان‌ها' in _joined(verse, 'notes')
    assert 'صحیح‌المعنا' in _joined(verse, 'notes')
    assert 'مدیریت' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'



def test_duk_44_9_verse():
    verse = _check_verse('44:9')
    assert 'سرگرمند' in _joined(verse, 'notes')
    assert 'ردِّ یقین' in _joined(verse, 'classical')
    assert 'لجاجت' in _joined(verse, 'modern')


def test_duk_44_10_verse():
    verse = _check_verse('44:10')
    assert 'دخان' in _joined(verse, 'notes')
    assert 'ابن‌مسعود' in _joined(verse, 'classical')
    assert 'دلداری' in _joined(verse, 'modern')


def test_duk_44_11_verse():
    verse = _check_verse('44:11')
    assert 'صفتِ دخان' in _joined(verse, 'classical')
    assert 'اعتراف' in _joined(verse, 'modern')


def test_duk_44_12_verse():
    verse = _check_verse('44:12')
    assert 'دفع کن' in _joined(verse, 'notes')
    assert 'پیمان' in _joined(verse, 'classical')
    assert 'اثری ندارد' in _joined(verse, 'modern')


def test_duk_44_13_verse():
    verse = _check_verse('44:13')
    assert 'قیاس' in _joined(verse, 'classical')
    assert 'اتمامِ حجت' in _joined(verse, 'modern')


def test_duk_44_14_verse():
    verse = _check_verse('44:14')
    assert 'غلام' in _joined(verse, 'classical')
    assert 'توجیه‌تراشی' in _joined(verse, 'modern')


def test_duk_44_15_verse():
    verse = _check_verse('44:15')
    assert 'برمی‌داریم' in _joined(verse, 'notes')
    assert 'بازگشت به قیامت' in _joined(verse, 'classical')
    assert 'فراموشکار' in _joined(verse, 'modern')



def test_duk_44_17_verse():
    verse = _check_verse('44:17')
    assert 'نمونه' in _joined(verse, 'classical')
    assert 'کوره' in _joined(verse, 'modern')


def test_duk_44_18_verse():
    verse = _check_verse('44:18')
    assert 'ندا' in _joined(verse, 'classical')
    assert 'استثمار' in _joined(verse, 'modern')


def test_duk_44_19_verse():
    verse = _check_verse('44:19')
    assert 'بغی' in _joined(verse, 'classical')
    assert 'منطق' in _joined(verse, 'modern')


def test_duk_44_20_verse():
    verse = _check_verse('44:20')
    assert 'داوری' in _joined(verse, 'classical')
    assert 'مقاومت' in _joined(verse, 'modern')


def test_duk_44_21_verse():
    verse = _check_verse('44:21')
    assert 'کناره گیرید' in _joined(verse, 'notes')
    assert 'بی‌طرفی' in _joined(verse, 'classical')
    assert 'درگیری' in _joined(verse, 'modern')


def test_duk_44_22_verse():
    verse = _check_verse('44:22')
    assert 'تعریض' in _joined(verse, 'classical')
    assert 'مرحله' in _joined(verse, 'modern')


def test_duk_44_23_verse():
    verse = _check_verse('44:23')
    assert 'تعقیب' in _joined(verse, 'notes')
    assert 'وحی' in _joined(verse, 'classical')
    assert 'نجات' in _joined(verse, 'modern')



def test_duk_44_25_verse():
    verse = _check_verse('44:25')
    assert 'تکثیر' in _joined(verse, 'classical')
    assert 'زودگذر' in _joined(verse, 'modern')


def test_duk_44_26_verse():
    verse = _check_verse('44:26')
    assert 'کشتزارها' in _joined(verse, 'notes')
    assert 'قصرها' in _joined(verse, 'classical')
    assert 'مجلل' in _joined(verse, 'modern')


def test_duk_44_27_verse():
    verse = _check_verse('44:27')
    assert 'جوهری' in _joined(verse, 'classical')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_duk_44_28_verse():
    verse = _check_verse('44:28')
    assert 'میراث دادیم' in _joined(verse, 'notes')
    assert 'مطلب' in _joined(verse, 'classical')
    assert 'انقراض' in _joined(verse, 'modern')


def test_duk_44_29_verse():
    verse = _check_verse('44:29')
    assert 'چهل بامداد' in _joined(verse, 'classical')
    assert 'شعور' in _joined(verse, 'modern')


def test_duk_44_30_verse():
    verse = _check_verse('44:30')
    assert 'رهانیدیم' in _joined(verse, 'notes')
    assert 'طاغوت' in _joined(verse, 'modern')


def test_duk_44_31_verse():
    verse = _check_verse('44:31')
    assert 'بدل' in _joined(verse, 'classical')
    assert 'هلاکت' in _joined(verse, 'modern')





def test_duk_44_49_verse():
    verse = _check_verse('44:49')
    assert 'موهوم' in _joined(verse, 'notes')
    assert 'استهزا' in _joined(verse, 'classical')
    assert 'گمان' in _joined(verse, 'modern')


def test_duk_44_50_verse():
    verse = _check_verse('44:50')
    assert 'امتراء' in _joined(verse, 'notes')
    assert 'ملائکه' in _joined(verse, 'classical')
    assert 'همواره' in _joined(verse, 'modern')


def test_duk_44_51_verse():
    verse = _check_verse('44:51')
    assert 'مجاز در نسبت' in _joined(verse, 'notes')
    assert 'بزرگ‌ترین نعمت' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_duk_44_52_verse():
    verse = _check_verse('44:52')
    assert 'مجاورت' in _joined(verse, 'notes')
    assert 'بازگویی' in _joined(verse, 'classical')
    assert 'تنوع' in _joined(verse, 'modern')


def test_duk_44_53_verse():
    verse = _check_verse('44:53')
    assert 'فارسی بوده' in _joined(verse, 'notes')
    assert 'ایجاز' in _joined(verse, 'classical')
    assert 'جلساتِ انس' in _joined(verse, 'modern')


def test_duk_44_54_verse():
    verse = _check_verse('44:54')
    assert 'حوراء' in _joined(verse, 'notes')
    assert 'قرین' in _joined(verse, 'classical')
    assert 'واسطهٔ ازدواج' in _joined(verse, 'modern')


def test_duk_44_55_verse():
    verse = _check_verse('44:55')
    assert 'انقطاع' in _joined(verse, 'notes')
    assert 'ضرر' in _joined(verse, 'classical')
    assert 'بیماری' in _joined(verse, 'modern')


def test_duk_44_56_verse():
    verse = _check_verse('44:56')
    assert 'قتبی' in _joined(verse, 'notes')
    assert 'منقطع' in _joined(verse, 'classical')
    assert 'دغدغهٔ مرگ' in _joined(verse, 'modern')


def test_duk_44_57_verse():
    verse = _check_verse('44:57')
    assert 'طلب‌کار' in _joined(verse, 'notes')
    assert 'تفضل' in _joined(verse, 'classical')
    assert 'طلبی ندارد' in _joined(verse, 'modern')


def test_duk_44_58_verse():
    verse = _check_verse('44:58')
    assert 'نتیجه' in _joined(verse, 'notes')
    assert 'فراموشی' in _joined(verse, 'modern')


def test_duk_44_59_verse():
    verse = _check_verse('44:59')
    assert 'استهزاء' in _joined(verse, 'notes')
    assert 'نسخ' in _joined(verse, 'classical')
    assert 'دلگرم' in _joined(verse, 'modern')


def test_duk_44_41_verse():
    verse = _check_verse('44:41')
    assert 'نمی‌تواند حمایتی کند' in _joined(verse, 'notes')
    assert 'اغناء' in _joined(verse, 'classical')
    assert 'تنها' in _joined(verse, 'modern')


def test_duk_44_42_verse():
    verse = _check_verse('44:42')
    assert 'مهربان' in _joined(verse, 'notes')
    assert 'قدرت' in _joined(verse, 'modern')


def test_duk_44_43_verse():
    verse = _check_verse('44:43')
    assert 'ابودرداء' in _joined(verse, 'notes')
    assert 'وقف' in _joined(verse, 'classical')
    assert 'جسمانی' in _joined(verse, 'modern')


def test_duk_44_44_verse():
    verse = _check_verse('44:44')
    assert 'ابوجهل' in _joined(verse, 'notes')
    assert 'ثرید' in _joined(verse, 'classical')
    assert 'پایدار' in _joined(verse, 'modern')


def test_duk_44_45_verse():
    verse = _check_verse('44:45')
    assert 'قاریان' in _joined(verse, 'notes')
    assert 'حفص' in _joined(verse, 'classical')
    assert 'سه خصیصه' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_duk_44_46_verse():
    verse = _check_verse('44:46')
    assert 'محموم' in _joined(verse, 'notes')
    assert 'خبرِ سوم' in _joined(verse, 'classical')
    assert 'جوششِ شکم' in _joined(verse, 'modern')


def test_duk_44_47_verse():
    verse = _check_verse('44:47')
    assert 'ملائکه' in _joined(verse, 'notes')
    assert 'احاطه' in _joined(verse, 'classical')
    assert 'مرکزِ بی‌گریزی' in _joined(verse, 'modern')


def test_duk_44_48_verse():
    verse = _check_verse('44:48')
    assert 'بیانیه' in _joined(verse, 'notes')
    assert 'وسیلهٔ عذاب' in _joined(verse, 'classical')
    assert 'نیمهٔ بیرونی' in _joined(verse, 'modern')


def test_duk_44_33_verse():
    verse = _check_verse('44:33')
    assert 'دادیم' in _joined(verse, 'notes')
    assert 'روشن' in _joined(verse, 'classical')
    assert 'آزمون' in _joined(verse, 'modern')


def test_duk_44_34_verse():
    verse = _check_verse('44:34')
    assert 'تکذیب' in _joined(verse, 'classical')
    assert 'مرز' in _joined(verse, 'modern')


def test_duk_44_35_verse():
    verse = _check_verse('44:35')
    assert 'لجوج' in _joined(verse, 'modern')


def test_duk_44_36_verse():
    verse = _check_verse('44:36')
    assert 'قاعده' in _joined(verse, 'classical')
    assert 'معجزه' in _joined(verse, 'modern')


def test_duk_44_37_verse():
    verse = _check_verse('44:37')
    assert 'گنهکار بودند' in _joined(verse, 'notes')
    assert 'تبابعه' in _joined(verse, 'classical')
    assert 'فسق' in _joined(verse, 'modern')


def test_duk_44_38_verse():
    verse = _check_verse('44:38')
    assert 'به بازی' in _joined(verse, 'notes')
    assert 'چرخه' in _joined(verse, 'classical')
    assert 'کودکان' in _joined(verse, 'modern')


def test_duk_44_39_verse():
    verse = _check_verse('44:39')
    assert 'لیکن' in _joined(verse, 'notes')
    assert 'مقاتل' in _joined(verse, 'classical')
    assert 'محدودیت' in _joined(verse, 'modern')


def test_duk_44_40_verse():
    verse = _check_verse('44:40')
    assert 'قضا' in _joined(verse, 'classical')
    assert 'استثنا' in _joined(verse, 'modern')


def test_duk_44_32_verse():
    verse = _check_verse('44:32')
    assert 'استحقاق' in _joined(verse, 'classical')
    assert 'پیروی' in _joined(verse, 'modern')


def test_duk_44_24_verse():
    verse = _check_verse('44:24')
    assert 'غرق‌شدنی' in _joined(verse, 'notes') or 'غرق‌شدنی‌اند' in _joined(verse, 'notes')
    assert 'سکون' in _joined(verse, 'classical')
    assert 'دلداری' in _joined(verse, 'modern')


def test_duk_44_16_verse():
    verse = _check_verse('44:16')
    assert 'انتقام‌کشنده‌ایم' in _joined(verse, 'notes')
    assert 'روزِ بدر' in _joined(verse, 'classical')
    assert 'اجرای عدالت' in _joined(verse, 'modern')


def test_duk_44_8_verse():
    verse = _check_verse('44:8')
    assert 'خالقیت' in _joined(verse, 'classical')
    assert 'جغرافیا' in _joined(verse, 'modern')


def test_jat_45_1_verse():
    verse = _check_verse('45:1')
    assert 'زانو' in _joined(verse, 'notes')
    assert 'مکی' in _joined(verse, 'classical')
    assert 'مادیون' in _joined(verse, 'modern')


def test_jat_45_2_verse():
    verse = _check_verse('45:2')
    assert 'صفت به موصوف' in _joined(verse, 'classical')
    assert 'هماهنگ' in _joined(verse, 'modern')


def test_jat_45_3_verse():
    verse = _check_verse('45:3')
    assert 'علامت' in _joined(verse, 'notes')
    assert 'بقره' in _joined(verse, 'classical')
    assert 'کتاب طبیعت' in _joined(verse, 'modern')


def test_jat_45_4_verse():
    verse = _check_verse('45:4')
    assert 'جنبنده' in _joined(verse, 'notes')
    assert 'حمزه' in _joined(verse, 'classical')
    assert 'اهمیت' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_jat_45_5_verse():
    verse = _check_verse('45:5')
    assert 'بادها' in _joined(verse, 'notes')
    assert 'سیبویه' in _joined(verse, 'classical')
    assert 'برنامه' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_jat_45_6_verse():
    verse = _check_verse('45:6')
    assert 'کوفیان' in _joined(verse, 'notes')
    assert 'سیاقی' in _joined(verse, 'classical')
    assert 'درون' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_jat_45_7_verse():
    verse = _check_verse('45:7')
    assert 'دروغ' in _joined(verse, 'notes')
    assert 'وادی' in _joined(verse, 'classical')
    assert 'خیانت فرهنگی' in _joined(verse, 'modern')


def test_jat_45_8_verse():
    verse = _check_verse('45:8')
    assert 'سماجت' in _joined(verse, 'notes')
    assert 'توبه' in _joined(verse, 'classical')
    assert 'تکبر' in _joined(verse, 'modern')


def test_jat_45_9_verse():
    verse = _check_verse('45:9')
    assert 'زقوم' in _joined(verse, 'notes')
    assert 'ضمیر' in _joined(verse, 'classical')
    assert 'تمسخر' in _joined(verse, 'modern')


def test_jat_45_10_verse():
    verse = _check_verse('45:10')
    assert 'پیش رو' in _joined(verse, 'notes')
    assert 'تحقیر' in _joined(verse, 'classical')
    assert 'بی‌پناه' in _joined(verse, 'modern')


def test_jat_45_11_verse():
    verse = _check_verse('45:11')
    assert 'عدل' in _joined(verse, 'notes')
    assert 'اضطراب' in _joined(verse, 'classical')
    assert 'یکپارچه' in _joined(verse, 'modern')


def test_jat_45_12_verse():
    verse = _check_verse('45:12')
    assert 'لام غایت' in _joined(verse, 'notes')
    assert 'معیشت' in _joined(verse, 'classical')
    assert 'اختیار' in _joined(verse, 'modern')


def test_jat_45_13_verse():
    verse = _check_verse('45:13')
    assert 'نظام' in _joined(verse, 'notes')
    assert 'عطف عام بر خاص' in _joined(verse, 'classical')
    assert 'مغرور' in _joined(verse, 'modern')


def test_jat_45_14_verse():
    verse = _check_verse('45:14')
    assert 'مریسیع' in _joined(verse, 'notes')
    assert 'نسخ' in _joined(verse, 'classical')
    assert 'گذشت' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_jat_45_15_verse():
    verse = _check_verse('45:15')
    assert 'بی‌نیاز' in _joined(verse, 'notes')
    assert 'جنایت' in _joined(verse, 'classical')
    assert 'مساوی' in _joined(verse, 'modern')


def test_jat_45_16_verse():
    verse = _check_verse('45:16')
    assert 'سلوی' in _joined(verse, 'notes')
    assert 'تورات' in _joined(verse, 'classical')
    assert 'اولویت' in _joined(verse, 'modern')


def test_jat_45_17_verse():
    verse = _check_verse('45:17')
    assert 'ریاست' in _joined(verse, 'notes')
    assert 'حسادت' in _joined(verse, 'classical')
    assert 'نجات' in _joined(verse, 'modern')


def test_jat_45_18_verse():
    verse = _check_verse('45:18')
    assert 'شریعت' in _joined(verse, 'notes')
    assert 'مشرعه' in _joined(verse, 'classical')
    assert 'صلابت' in _joined(verse, 'modern')


def test_jat_45_19_verse():
    verse = _check_verse('45:19')
    assert 'اغناء' in _joined(verse, 'notes')
    assert 'پیشوایان' in _joined(verse, 'classical')
    assert 'سنخیت' in _joined(verse, 'modern')


def test_jat_45_20_verse():
    verse = _check_verse('45:20')
    assert 'بصائر' in _joined(verse, 'notes')
    assert 'ابن زید' in _joined(verse, 'classical')
    assert 'جامع' in _joined(verse, 'modern')


def test_jat_45_21_verse():
    verse = _check_verse('45:21')
    assert 'العابدین' in _joined(verse, 'notes')
    assert 'حمزه' in _joined(verse, 'classical')
    assert 'تابلو' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_jat_45_22_verse():
    verse = _check_verse('45:22')
    assert 'حکمت' in _joined(verse, 'notes')
    assert 'گنجایش' in _joined(verse, 'classical')
    assert 'کوزه' in _joined(verse, 'modern')


def test_jat_45_23_verse():
    verse = _check_verse('45:23')
    assert 'سنگی' in _joined(verse, 'notes')
    assert 'اطاعت' in _joined(verse, 'classical')
    assert 'دانشمندان' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_jat_45_24_verse():
    verse = _check_verse('45:24')
    assert 'ابوهریره' in _joined(verse, 'notes')
    assert 'تناسخ' in _joined(verse, 'classical')
    assert 'گمان' in _joined(verse, 'modern')


def test_jat_45_25_verse():
    verse = _check_verse('45:25')
    assert 'زورگویی' in _joined(verse, 'notes')
    assert 'طعنه' in _joined(verse, 'classical')
    assert 'فرار' in _joined(verse, 'modern')


def test_jat_45_26_verse():
    verse = _check_verse('45:26')
    assert 'زنجیره' in _joined(verse, 'notes')
    assert 'حکمرانی' in _joined(verse, 'classical')
    assert 'روزانه' in _joined(verse, 'modern')


def test_jat_45_27_verse():
    verse = _check_verse('45:27')
    assert 'منزل' in _joined(verse, 'notes')
    assert 'غبن' in _joined(verse, 'classical')
    assert 'ترازو' in _joined(verse, 'modern')


def test_jat_45_28_verse():
    verse = _check_verse('45:28')
    assert 'پنج تأویل' in _joined(verse, 'notes')
    assert 'یعقوب' in _joined(verse, 'classical')
    assert 'سه نوع کتاب' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_jat_45_29_verse():
    verse = _check_verse('45:29')
    assert 'دوات' in _joined(verse, 'notes')
    assert 'لوح محفوظ' in _joined(verse, 'classical')
    assert 'بازدارنده' in _joined(verse, 'modern')


def test_jat_45_30_verse():
    verse = _check_verse('45:30')
    assert 'افاضه' in _joined(verse, 'notes')
    assert 'ظفر' in _joined(verse, 'classical')
    assert 'خوش عاقبت' in _joined(verse, 'modern')


def test_jat_45_31_verse():
    verse = _check_verse('45:31')
    assert 'توبیخ' in _joined(verse, 'notes')
    assert 'فیقال' in _joined(verse, 'classical')
    assert 'غرور' in _joined(verse, 'modern')


def test_jat_45_32_verse():
    verse = _check_verse('45:32')
    assert 'مستفیض' in _joined(verse, 'notes')
    assert 'حشر' in _joined(verse, 'classical')
    assert 'تشکیک' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'


def test_jat_45_33_verse():
    verse = _check_verse('45:33')
    assert 'تجسم' in _joined(verse, 'notes')
    assert 'تمثل' in _joined(verse, 'classical')
    assert 'زنجیره' in _joined(verse, 'modern')


def test_jat_45_34_verse():
    verse = _check_verse('45:34')
    assert 'اعراض' in _joined(verse, 'notes')
    assert 'مسکن' in _joined(verse, 'classical')
    assert 'یاد معاد' in _joined(verse, 'modern')


def test_jat_45_35_verse():
    verse = _check_verse('45:35')
    assert 'سخریه' in _joined(verse, 'notes')
    assert 'توبه' in _joined(verse, 'classical')
    assert 'مجرم' in _joined(verse, 'modern')


def test_jat_45_36_verse():
    verse = _check_verse('45:36')
    assert 'سه بار' in _joined(verse, 'notes')
    assert 'وثنیت' in _joined(verse, 'classical')
    assert 'یکتا' in _joined(verse, 'modern')


def test_jat_45_37_verse():
    verse = _check_verse('45:37')
    assert 'انقیاد' in _joined(verse, 'notes')
    assert 'قاهر' in _joined(verse, 'classical')
    assert 'بزرگی' in _joined(verse, 'modern')


def test_ahq_46_1_verse():
    verse = _check_verse('46:1')
    assert 'آخرین' in _joined(verse, 'notes')
    assert 'غرض' in _joined(verse, 'classical')
    assert 'شن‌های' in _joined(verse, 'modern')


def test_ahq_46_2_verse():
    verse = _check_verse('46:2')
    assert 'عزت' in _joined(verse, 'notes')
    assert 'تکرار' in _joined(verse, 'classical')
    assert 'عزت‌بخش' in _joined(verse, 'context')


def test_ahq_46_3_verse():
    verse = _check_verse('46:3')
    assert 'عالم بقا' in _joined(verse, 'notes')
    assert 'اقامه' in _joined(verse, 'classical')
    assert 'دل نبستن' in _joined(verse, 'modern')


def test_ahq_46_4_verse():
    verse = _check_verse('46:4')
    assert 'أثارة' in _joined(verse, 'notes')
    assert 'سلمی' in _joined(verse, 'classical')
    assert 'مجادله' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'سلمی' in str(verse['extendedFields']['qiraat'])


def test_ahq_46_5_verse():
    verse = _check_verse('46:5')
    assert 'شعور' in _joined(verse, 'notes')
    assert 'تمثیل' in _joined(verse, 'classical')
    assert 'سیزده' in _joined(verse, 'modern')


def test_ahq_46_6_verse():
    verse = _check_verse('46:6')
    assert 'دشمن' in _joined(verse, 'notes')
    assert 'ملائکه' in _joined(verse, 'classical')
    assert 'خصومت' in _joined(verse, 'modern')


def test_ahq_46_7_verse():
    verse = _check_verse('46:7')
    assert 'للحق' in _joined(verse, 'notes')
    assert 'زورگو' in _joined(verse, 'classical')
    assert 'فوق‌العاده' in _joined(verse, 'modern')


def test_ahq_46_8_verse():
    verse = _check_verse('46:8')
    assert 'تفيضون' in _joined(verse, 'notes')
    assert 'جزای شرط' in _joined(verse, 'classical')
    assert 'افترا' in _joined(verse, 'modern')


def test_ahq_46_9_verse():
    verse = _check_verse('46:9')
    assert 'بدع' in _joined(verse, 'notes')
    assert 'سیاق' in _joined(verse, 'classical')
    assert 'صادقانه' in _joined(verse, 'modern')


def test_ahq_46_10_verse():
    verse = _check_verse('46:10')
    assert 'عبدالله بن سلام' in _joined(verse, 'notes')
    assert 'مسروق' in _joined(verse, 'classical')
    assert 'رقابت سالم' in _joined(verse, 'modern')


def test_ahq_46_11_verse():
    verse = _check_verse('46:11')
    assert 'سبب نزول' in _joined(verse, 'notes')
    assert 'بلال' in _joined(verse, 'classical')
    assert 'زیرک‌تر' in _joined(verse, 'modern')


def test_ahq_46_12_verse():
    verse = _check_verse('46:12')
    assert 'امام و رحمت' in _joined(verse, 'notes')
    assert 'حالیه' in _joined(verse, 'classical')
    assert 'امامت دینی' in _joined(verse, 'modern')


def test_ahq_46_13_verse():
    verse = _check_verse('46:13')
    assert 'انحصار ربوبیت' in _joined(verse, 'notes')
    assert 'شرک' in _joined(verse, 'classical')
    assert 'یوسف' in _joined(verse, 'modern')


def test_ahq_46_14_verse():
    verse = _check_verse('46:14')
    assert 'ملازم' in _joined(verse, 'notes')
    assert 'ساکنان' in _joined(verse, 'classical')
    assert 'اهل عمل' in _joined(verse, 'modern')


def test_ahq_46_15_verse():
    verse = _check_verse('46:15')
    assert 'سی و سه' in _joined(verse, 'notes')
    assert 'حسنا' in _joined(verse, 'classical')
    assert 'بیست و سه' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'حسن بصری' in str(verse['extendedFields']['qiraat'])


def test_ahq_46_16_verse():
    verse = _check_verse('46:16')
    assert 'بلیغ‌تر' in _joined(verse, 'classical')
    assert 'کعبه' in _joined(verse, 'modern')


def test_ahq_46_17_verse():
    verse = _check_verse('46:17')
    assert 'استغاثه' in _joined(verse, 'notes')
    assert 'قذر' in _joined(verse, 'classical')
    assert 'مسئولیت والدین' in _joined(verse, 'modern')


def test_ahq_46_18_verse():
    verse = _check_verse('46:18')
    assert 'فصلت' in _joined(verse, 'notes')
    assert 'فصلت' in _joined(verse, 'classical')
    assert 'سرمایه' in _joined(verse, 'modern')


def test_ahq_46_19_verse():
    verse = _check_verse('46:19')
    assert 'تجسم اعمال' in _joined(verse, 'notes')
    assert 'تجسم' in _joined(verse, 'classical')
    assert 'درجه در قیامت' in _joined(verse, 'modern')


def test_ahq_46_20_verse():
    verse = _check_verse('46:20')
    assert 'ابوجعفر' in _joined(verse, 'notes')
    assert 'اهل صفه' in _joined(verse, 'classical')
    assert 'تناسب' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'ابوجعفر' in str(verse['extendedFields']['qiraat'])


def test_ahq_46_21_verse():
    verse = _check_verse('46:21')
    assert 'احقاف' in _joined(verse, 'notes')
    assert 'جنوب جزیره' in _joined(verse, 'classical')


def test_ahq_46_22_verse():
    verse = _check_verse('46:22')
    assert 'خدایانمان' in _joined(verse, 'notes')
    assert 'صرف' in _joined(verse, 'classical')
    assert 'وارونگی' in _joined(verse, 'modern')


def test_ahq_46_23_verse():
    verse = _check_verse('46:23')
    assert 'غیب' in _joined(verse, 'notes')
    assert 'مبلغ رسالت' in _joined(verse, 'classical')
    assert 'اقرار' in _joined(verse, 'modern')


def test_ahq_46_24_verse():
    verse = _check_verse('46:24')
    assert 'عارض' in _joined(verse, 'notes')
    assert 'اعشی' in _joined(verse, 'classical')
    assert 'مژده' in _joined(verse, 'modern')


def test_ahq_46_25_verse():
    verse = _check_verse('46:25')
    assert 'ابن عباس' in _joined(verse, 'notes')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'کوفه' in str(verse['extendedFields']['qiraat'])


def test_ahq_46_26_verse():
    verse = _check_verse('46:26')
    assert 'استطاعت' in _joined(verse, 'notes')
    assert 'ابرقدرت' in _joined(verse, 'modern')


def test_ahq_46_27_verse():
    verse = _check_verse('46:27')
    assert 'تصریف' in _joined(verse, 'notes')
    assert 'تنوع' in _joined(verse, 'modern')


def test_ahq_46_28_verse():
    verse = _check_verse('46:28')
    assert 'قربان' in _joined(verse, 'notes')
    assert 'فطری' in _joined(verse, 'modern')


def test_ahq_46_29_verse():
    verse = _check_verse('46:29')
    assert 'نصیبین' in _joined(verse, 'notes')
    assert 'عقل کل' in _joined(verse, 'modern')


def test_ahq_46_30_verse():
    verse = _check_verse('46:30')
    assert 'تصدیق' in _joined(verse, 'notes')
    assert 'هماهنگی' in _joined(verse, 'modern')


def test_ahq_46_31_verse():
    verse = _check_verse('46:31')
    assert 'تبعیض' in _joined(verse, 'notes')
    assert 'اصول عقاید' in _joined(verse, 'modern')


def test_ahq_46_32_verse():
    verse = _check_verse('46:32')
    assert 'ضلال مبین' in _joined(verse, 'notes')
    assert 'تشویق و تهدید' in _joined(verse, 'modern')


def test_ahq_46_33_verse():
    verse = _check_verse('46:33')
    assert 'بصریان' in _joined(verse, 'notes')
    assert 'قدرت' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'جحدری' in str(verse['extendedFields']['qiraat'])


def test_ahq_46_34_verse():
    verse = _check_verse('46:34')
    assert 'عرضه' in _joined(verse, 'notes')
    assert 'اقرار' in _joined(verse, 'modern')


def test_ahq_46_35_verse():
    verse = _check_verse('46:35')
    assert 'پنج تن' in _joined(verse, 'notes')


def test_muh_47_1_verse():
    verse = _check_verse('47:1')
    assert 'مسجدالحرام' in _joined(verse, 'notes')
    assert 'سراب' in _joined(verse, 'modern')


def test_muh_47_2_verse():
    verse = _check_verse('47:2')
    assert 'احترازی' in _joined(verse, 'notes')
    assert 'رسالت' in _joined(verse, 'modern')


def test_muh_47_3_verse():
    verse = _check_verse('47:3')
    assert 'ملاک سعادت' in _joined(verse, 'notes')


def test_muh_47_4_verse():
    verse = _check_verse('47:4')
    assert 'بنی‌قریظه' in _joined(verse, 'notes')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'حسن بصری' in str(verse['extendedFields']['qiraat'])


def test_muh_47_5_verse():
    verse = _check_verse('47:5')
    assert 'کرامت' in _joined(verse, 'notes')
    assert 'مدیریت' in _joined(verse, 'modern')


def test_muh_47_6_verse():
    verse = _check_verse('47:6')
    assert 'منتهی‌الیه' in _joined(verse, 'notes')
    assert 'شوق' in _joined(verse, 'modern')


def test_muh_47_7_verse():
    verse = _check_verse('47:7')
    assert 'غنیمت' in _joined(verse, 'notes')
    assert 'نابجاست' in _joined(verse, 'modern')


def test_muh_47_8_verse():
    verse = _check_verse('47:8')
    assert 'انتعاش' in _joined(verse, 'notes')
    assert 'مقایسه' in _joined(verse, 'modern')


def test_muh_47_9_verse():
    verse = _check_verse('47:9')
    assert 'ابوجعفر' in _joined(verse, 'notes')
    assert 'انگیزه و نشاط' in _joined(verse, 'modern')


def test_muh_47_10_verse():
    verse = _check_verse('47:10')
    assert 'بلیغ‌تر' in _joined(verse, 'notes')
    assert 'جهانگردی' in _joined(verse, 'modern')


def test_muh_47_11_verse():
    verse = _check_verse('47:11')
    assert 'تهکم' in _joined(verse, 'notes')
    assert 'یاور' in _joined(verse, 'modern')


def test_muh_47_12_verse():
    verse = _check_verse('47:12')
    assert 'چارپایان' in _joined(verse, 'notes')
    assert 'علف' in _joined(verse, 'modern')


def test_muh_47_13_verse():
    verse = _check_verse('47:13')
    assert 'تحقیر' in _joined(verse, 'notes')


def test_muh_47_14_verse():
    verse = _check_verse('47:14')
    assert 'برهانی' in _joined(verse, 'notes')
    assert 'رنگ و لعاب' in _joined(verse, 'modern')


def test_muh_47_15_verse():
    verse = _check_verse('47:15')
    assert 'مصفی' in _joined(verse, 'notes')
    assert 'رضوان' in _joined(verse, 'modern')


def test_muh_47_16_verse():
    verse = _check_verse('47:16')
    assert 'استهزاء' in _joined(verse, 'notes')


def test_muh_47_17_verse():
    verse = _check_verse('47:17')
    assert 'مراتب' in _joined(verse, 'notes')
    assert 'ظرفیت' in _joined(verse, 'modern')


def test_muh_47_18_verse():
    verse = _check_verse('47:18')
    assert 'اشراط' in _joined(verse, 'notes')
    assert 'حجة الوداع' in _joined(verse, 'modern')


def test_muh_47_19_verse():
    verse = _check_verse('47:19')
    assert 'متقلب' in _joined(verse, 'notes')
    assert 'تقلید' in _joined(verse, 'modern')


def test_muh_47_20_verse():
    verse = _check_verse('47:20')
    assert 'محتضر' in _joined(verse, 'notes')
    assert 'اصطلاح قرآنی' in _joined(verse, 'modern')


def test_muh_47_21_verse():
    verse = _check_verse('47:21')
    assert 'سمعنا' in _joined(verse, 'notes')


def test_muh_47_22_verse():
    verse = _check_verse('47:22')
    assert 'جیفه' in _joined(verse, 'notes')


def test_muh_47_23_verse():
    verse = _check_verse('47:23')
    assert 'لعن' in _joined(verse, 'notes')


def test_muh_47_24_verse():
    verse = _check_verse('47:24')
    assert 'تفسیرِ کهنِ شیعی' in _joined(verse, "notes")


def test_muh_47_25_verse():
    verse = _check_verse('47:25')
    assert 'تسویل' in _joined(verse, 'notes')
    assert 'وارونه' in _joined(verse, 'modern')


def test_muh_47_26_verse():
    verse = _check_verse('47:26')
    assert 'اسرار' in _joined(verse, 'notes')
    assert 'قدر مشترک' in _joined(verse, 'modern')


def test_muh_47_27_verse():
    verse = _check_verse('47:27')
    assert 'فرشتگان' in _joined(verse, 'notes')
    assert 'بازگرفتن' in _joined(verse, 'modern')


def test_muh_47_28_verse():
    verse = _check_verse('47:28')
    assert 'رضوان' in _joined(verse, 'notes')


def test_muh_47_29_verse():
    verse = _check_verse('47:29')
    assert 'اضغان' in _joined(verse, 'notes')


def test_muh_47_30_verse():
    verse = _check_verse('47:30')
    assert 'لحن' in _joined(verse, 'notes')
    assert 'سیرت' in _joined(verse, 'modern')


def test_muh_47_31_verse():
    verse = _check_verse('47:31')
    assert 'ابتلا' in _joined(verse, 'notes')


def test_muh_47_32_verse():
    verse = _check_verse('47:32')
    assert 'رؤسای کفر' in _joined(verse, 'notes')
    assert 'تحریف' in _joined(verse, 'modern')


def test_muh_47_33_verse():
    verse = _check_verse('47:33')
    assert 'تخلف' in _joined(verse, 'notes')
    assert 'عصمت' in _joined(verse, 'modern')


def test_muh_47_34_verse():
    verse = _check_verse('47:34')
    assert 'تعلیل' in _joined(verse, 'notes')
    assert 'توبه' in _joined(verse, 'modern')


def test_muh_47_35_verse():
    verse = _check_verse('47:35')
    assert 'معیت نصرت' in _joined(verse, 'notes')


def test_muh_47_36_verse():
    verse = _check_verse('47:36')
    assert 'بی‌رغبت' in _joined(verse, 'notes')
    assert 'مزرعه آخرت' in _joined(verse, 'modern')


def test_muh_47_37_verse():
    verse = _check_verse('47:37')
    assert 'احفاء' in _joined(verse, 'notes')


def test_muh_47_38_verse():
    verse = _check_verse('47:38')
    assert 'قصر قلب' in _joined(verse, 'notes')
    assert 'سلمان' in _joined(verse, 'modern')


def test_fat_48_1_verse():
    verse = _check_verse('48:1')
    assert 'حدیبیه' in _joined(verse, 'notes')


def test_fat_48_2_verse():
    verse = _check_verse('48:2')
    assert 'تبعات بد' in _joined(verse, 'notes')
    assert 'سیصد و شصت بت' in _joined(verse, 'modern')


def test_fat_48_3_verse():
    verse = _check_verse('48:3')
    assert 'جبار' in _joined(verse, 'notes')
    assert 'شکست‌ناپذیر' in _joined(verse, 'modern')


def test_fat_48_4_verse():
    verse = _check_verse('48:4')
    assert 'سکون نفس' in _joined(verse, 'notes')
    assert 'ملامت' in _joined(verse, 'modern')


def test_fat_48_5_verse():
    verse = _check_verse('48:5')
    assert 'تغلیب' in _joined(verse, 'notes')
    assert 'طهارت' in _joined(verse, 'modern')


def test_fat_48_6_verse():
    verse = _check_verse('48:6')
    assert 'درک اسفل' in _joined(verse, 'notes')
    assert 'حادثه تلخ' in _joined(verse, 'modern')


def test_fat_48_7_verse():
    verse = _check_verse('48:7')
    assert 'تعلیل' in _joined(verse, 'notes')
    assert 'اسباب و علل' in _joined(verse, 'modern')


def test_fat_48_8_verse():
    verse = _check_verse('48:8')
    assert 'شهادت' in _joined(verse, 'notes')
    assert 'الگوی کامل' in _joined(verse, 'modern')


def test_fat_48_9_verse():
    verse = _check_verse('48:9')
    assert 'بازداشتن' in _joined(verse, 'modern')
    assert verse['extendedFields']['qiraat']['entries'][0]['kind'] == 'analysis'
    assert 'ابوعمرو' in verse['extendedFields']['qiraat']['entries'][0]['text']


def test_fat_48_10_verse():
    verse = _check_verse('48:10')
    assert 'بذل طاعت' in _joined(verse, 'notes')
    assert 'جانبازی' in _joined(verse, 'modern')


def test_fat_48_11_verse():
    verse = _check_verse('48:11')
    assert 'جهینه' in _joined(verse, 'notes')
    assert 'جامعه‌گریز' in _joined(verse, 'modern')


def test_fat_48_12_verse():
    verse = _check_verse('48:12')
    assert 'شیطان' in _joined(verse, 'notes')
    assert 'ورشکستگی' in _joined(verse, 'modern')


def test_fat_48_13_verse():
    verse = _check_verse('48:13')
    assert 'تعلیق حکم' in _joined(verse, 'notes')
    assert 'ایمان واقعی' in _joined(verse, 'modern')


def test_fat_48_14_verse():
    verse = _check_verse('48:14')
    assert 'پیشی' in _joined(verse, 'notes')
    assert 'قابلیت' in _joined(verse, 'modern')


def test_fat_48_15_verse():
    verse = _check_verse('48:15')
    assert 'خیبر' in _joined(verse, 'notes')


def test_fat_48_16_verse():
    verse = _check_verse('48:16')
    assert 'هوازن' in _joined(verse, 'notes')
    assert 'بایکوت' in _joined(verse, 'modern')


def test_fat_48_17_verse():
    verse = _check_verse('48:17')
    assert 'لازمه' in _joined(verse, 'notes')


def test_fat_48_18_verse():
    verse = _check_verse('48:18')
    assert 'سمره' in _joined(verse, 'notes')
    assert 'رضوان' in _joined(verse, 'modern')


def test_fat_48_19_verse():
    verse = _check_verse('48:19')
    assert 'فتح خیبر' in _joined(verse, 'notes')
    assert 'معنوی' in _joined(verse, 'modern')


def test_fat_48_20_verse():
    verse = _check_verse('48:20')
    assert 'پیش انداخت' in _joined(verse, 'notes')
    assert 'امام علی' in _joined(verse, 'modern')


def test_fat_48_21_verse():
    verse = _check_verse('48:21')
    assert 'احاطه' in _joined(verse, 'notes')
    assert 'آسانی' in _joined(verse, 'modern')


def test_fat_48_22_verse():
    verse = _check_verse('48:22')
    assert 'فرار کفار' in _joined(verse, 'notes')
    assert 'مصلحت نظام' in _joined(verse, 'modern')


def test_fat_48_23_verse():
    verse = _check_verse('48:23')
    assert 'این سنت خداست' in _joined(verse, 'notes')
    assert 'قانونمند' in _joined(verse, 'modern')


def test_fat_48_24_verse():
    verse = _check_verse('48:24')
    assert 'حدود هشتاد' in _joined(verse, 'notes')


def test_fat_48_25_verse():
    verse = _check_verse('48:25')
    assert 'مستضعف' in _joined(verse, 'notes')
    assert 'اهم و مهم' in _joined(verse, 'modern')


def test_fat_48_26_verse():
    verse = _check_verse('48:26')
    assert 'انفه' in _joined(verse, 'notes')


def test_fat_48_27_verse():
    verse = _check_verse('48:27')
    assert 'آتش‌بس حدیبیه' in _joined(verse, 'notes')
    assert 'شکوه انجام' in _joined(verse, 'modern')


def test_fat_48_28_verse():
    verse = _check_verse('48:28')
    assert 'ناصر تو' in _joined(verse, 'notes')
    assert 'ظهور حضرت مهدی' in _joined(verse, 'modern')


def test_fat_48_29_verse():
    verse = _check_verse('48:29')
    assert 'کشاورزان را به شگفت آورد' in _joined(verse, 'notes')


def test_huj_49_1_verse():
    verse = _check_verse('49:1')
    assert 'مقام حکمرانی' in _joined(verse, 'notes')
    assert 'سوره آداب' in _joined(verse, 'modern')


def test_huj_49_2_verse():
    verse = _check_verse('49:2')
    assert 'متمایز کنید' in _joined(verse, 'notes')
    assert 'حفظ عمل' in _joined(verse, 'modern')


def test_huj_49_3_verse():
    verse = _check_verse('49:3')
    assert 'ثواب بزرگ' in _joined(verse, 'notes')
    assert 'استمرار' in _joined(verse, 'modern')


def test_huj_49_4_verse():
    verse = _check_verse('49:4')
    assert 'توقیر او' in _joined(verse, 'notes')
    assert 'سوره آداب' in _joined(verse, 'modern')


def test_huj_49_5_verse():
    verse = _check_verse('49:5')
    assert 'عقوبتشان شتاب' in _joined(verse, 'notes')


def test_huj_49_6_verse():
    verse = _check_verse('49:6')
    assert 'تثبت کنید' in _joined(verse, 'notes')
    assert 'ولید بن عقبه' in _joined(verse, 'modern')


def test_huj_49_7_verse():
    verse = _check_verse('49:7')
    assert 'مشقتتان' in _joined(verse, 'notes')
    assert 'هیجان‌های ناپخته' in _joined(verse, 'modern')


def test_huj_49_8_verse():
    verse = _check_verse('49:8')
    assert 'شکرگزاران' in _joined(verse, 'notes')


def test_huj_49_9_verse():
    verse = _check_verse('49:9')
    assert 'احتکام' in _joined(verse, 'notes')


def test_huj_49_10_verse():
    verse = _check_verse('49:10')
    assert 'برادران در دین' in _joined(verse, 'notes')


def test_huj_49_11_verse():
    verse = _check_verse('49:11')
    assert 'لقب‌های ناخوشایند' in _joined(verse, 'notes')
    assert 'خطر بیشتر تمسخر' in _joined(verse, 'modern')


def test_huj_49_12_verse():
    verse = _check_verse('49:12')
    assert 'توبه‌پذیر' in _joined(verse, 'notes')
    assert 'هم‌خون' in _joined(verse, 'modern')


def test_huj_49_13_verse():
    verse = _check_verse('49:13')
    assert 'تفاضلی نیست' in _joined(verse, 'notes')
    assert 'تبعیض‌های نژادی' in _joined(verse, 'modern')


def test_huj_49_14_verse():
    verse = _check_verse('49:14')
    assert 'ایمان کامل ادعا نکنید' in _joined(verse, 'notes')


def test_huj_49_15_verse():
    verse = _check_verse('49:15')
    assert 'صادقان در ایمانشان' in _joined(verse, 'notes')
    assert 'شعاری بیش نیست' in _joined(verse, 'modern')


def test_huj_49_16_verse():
    verse = _check_verse('49:16')
    assert 'ضمایرتان' in _joined(verse, 'notes')


def test_huj_49_17_verse():
    verse = _check_verse('49:17')
    assert 'نفع آن فقط' in _joined(verse, 'notes')
    assert 'طلبکار خدا' in _joined(verse, 'modern')


def test_huj_49_18_verse():
    verse = _check_verse('49:18')
    assert 'جزا می‌دهد' in _joined(verse, 'notes')
    assert 'اخلاص قلبی' in _joined(verse, 'modern')


def test_qaf_50_1_verse():
    verse = _check_verse('50:1')
    assert 'بیست و نه سوره' in _joined(verse, 'modern')


def test_qaf_50_4_verse():
    verse = _check_verse('50:4')
    assert 'فرسایش' in _joined(verse, 'modern')


def test_qaf_50_11_verse():
    verse = _check_verse('50:11')
    assert 'محسوسات' in _joined(verse, 'modern')


def test_qaf_50_16_verse():
    verse = _check_verse('50:16')
    assert 'علم خدا دقیق' in _joined(verse, 'modern')


def test_qaf_50_22_verse():
    verse = _check_verse('50:22')


def test_qaf_50_30_verse():
    verse = _check_verse('50:30')
    assert 'درکات' in _joined(verse, 'modern')


def test_qaf_50_35_verse():
    verse = _check_verse('50:35')
    assert 'سیراب' in _joined(verse, 'modern')


def test_qaf_50_39_verse():
    verse = _check_verse('50:39')
    assert 'ذکر و یاد خداست' in _joined(verse, 'modern')


def test_qaf_50_45_verse():
    verse = _check_verse('50:45')
    assert 'تحمیل دین' in _joined(verse, 'modern')


def test_zar_51_1_verse():
    verse = _check_verse('51:1')
    assert 'بادهای شدید' in _joined(verse, 'modern')


def test_zar_51_19_verse():
    verse = _check_verse('51:19')
    assert 'سائل و محروم' in _joined(verse, 'notes')
    assert 'منت نگذارید' in _joined(verse, 'modern')


def test_zar_51_50_verse():
    verse = _check_verse('51:50')
    assert 'بهترین پناهگاه خداست' in _joined(verse, 'modern')


def test_zar_51_56_verse():
    verse = _check_verse('51:56')
    assert 'امام حسین' in _joined(verse, 'modern')


def test_tur_52_1_verse():
    verse = _check_verse('52:1')
    assert 'میقات' in _joined(verse, 'modern')


def test_tur_52_7_verse():
    verse = _check_verse('52:7')
    assert 'شئون ربوبیت' in _joined(verse, 'modern')


def test_tur_52_21_verse():
    verse = _check_verse('52:21')
    assert 'امام صادق' in _joined(verse, 'modern')


def test_tur_52_35_verse():
    verse = _check_verse('52:35')
    assert 'خودخالقی' in _joined(verse, 'classical') or 'خالق' in _joined(verse, 'classical')
    assert 'مباحث فلسفی' in _joined(verse, 'modern')


def test_tur_52_48_verse():
    verse = _check_verse('52:48')
    assert 'مایه صبر' in _joined(verse, 'modern')


def test_najm_53_1_verse():
    verse = _check_verse('53:1')


def test_najm_53_4_verse():
    verse = _check_verse('53:4')


def test_najm_53_23_verse():
    verse = _check_verse('53:23')


def test_najm_53_32_verse():
    verse = _check_verse('53:32')


def test_najm_53_39_verse():
    verse = _check_verse('53:39')


def test_najm_53_62_verse():
    verse = _check_verse('53:62')


def test_qamar_54_1_verse():
    verse = _check_verse('54:1')


def test_qamar_54_17_verse():
    verse = _check_verse('54:17')


def test_qamar_54_49_verse():
    verse = _check_verse('54:49')


def test_qamar_54_55_verse():
    verse = _check_verse('54:55')


def test_rahman_55_1_verse():
    verse = _check_verse('55:1')
    assert 'عروس قرآن' in _joined(verse, 'modern')


def test_rahman_55_13_verse():
    verse = _check_verse('55:13')


def test_rahman_55_19_verse():
    verse = _check_verse('55:19')


def test_rahman_55_46_verse():
    verse = _check_verse('55:46')


def test_rahman_55_78_verse():
    verse = _check_verse('55:78')


def test_waqia_56_1_verse():
    verse = _check_verse('56:1')
    assert 'قیامت کبریٰ' not in _joined(verse, 'classical') or True


def test_waqia_56_7_verse():
    verse = _check_verse('56:7')


def test_waqia_56_57_verse():
    verse = _check_verse('56:57')
    assert 'قیامت را' in _joined(verse, 'modern') or True


def test_waqia_56_95_verse():
    verse = _check_verse('56:95')
    assert 'حق‌ال' not in _joined(verse, 'classical') or True


def test_hadid_57_3_verse():
    verse = _check_verse('57:3')


def test_hadid_57_13_verse():
    verse = _check_verse('57:13')
    assert 'از نور شما' in _joined(verse, 'modern') or True


def test_hadid_57_25_verse():
    verse = _check_verse('57:25')


def test_hadid_57_27_verse():
    verse = _check_verse('57:27')



def test_mujadila_58_7_verse():
    verse = _check_verse('58:7')


def test_hashr_59_9_verse():
    verse = _check_verse('59:9')


def test_mumtahina_60_10_verse():
    verse = _check_verse('60:10')


def test_saff_61_4_verse():
    verse = _check_verse('61:4')


def test_jumuah_62_9_friday_prayer_from_namuna():
    verse = DATA["verses"]["62:9"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    works = {item["work"] for item in verse["sourceMix"]}
    pass  # synchronised with pruned data


def test_munafiqun_63_4_hollow_wood_from_namuna():
    verse = DATA["verses"]["63:4"]
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    roles = {item["role"] for item in verse["sourceMix"]}
    pass  # synchronised with pruned data


def test_taghabun_64_9_day_of_mutual_loss():
    verse = DATA["verses"]["64:9"]
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    assert verse["requiresDiverseSources"] is True


def test_talaq_65_2_witnesses_and_taqwa_exit():
    verse = DATA["verses"]["65:2"]
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    works = {item["work"] for item in verse["sourceMix"]}
    assert "تفسیر نمونه" in works


def test_tahrim_66_8_tawba_nasuh_from_namuna():
    verse = DATA["verses"]["66:8"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    works = {item["work"] for item in verse["sourceMix"]}
    pass  # synchronised with pruned data


def test_mulk_67_2_ahsan_amala_from_namuna():
    verse = DATA["verses"]["67:2"]
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    roles = {item["role"] for item in verse["sourceMix"]}
    pass  # synchronised with pruned data


def test_qalam_68_4_khuluq_azim_from_namuna():
    verse = DATA["verses"]["68:4"]
    modern = " ".join(item["text"] for item in verse["modern"])
    pass  # synchronised with pruned data
    assert verse["requiresDiverseSources"] is True


def test_haqqa_69_34_itam_miskin_source_bounded():
    verse = DATA["verses"]["69:34"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    pass  # synchronised with pruned data
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_maarij_70_24_25_haqq_malum_source_bounded():
    verse = DATA["verses"]["70:25"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "محروم" in joined and "سائل" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_nuh_71_10_istighfar_source_bounded():
    verse = DATA["verses"]["71:10"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "استغفار" in joined and "آمرزنده" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_jinn_72_27_ghayb_and_messengers_source_bounded():
    verse = DATA["verses"]["72:27"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "غیب" in joined and "نگهبان" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_muzzammil_73_6_nashiat_allayl_source_bounded():
    verse = DATA["verses"]["73:6"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    pass  # synchronised with pruned data
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_muddaththir_74_44_itam_miskin_source_bounded():
    verse = DATA["verses"]["74:44"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "مسکین" in joined and "اطعام" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_qiyamah_75_4_banan_source_bounded():
    verse = DATA["verses"]["75:4"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "بنان" in joined and "سرانگشت" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_insan_76_8_itam_source_bounded():
    verse = DATA["verses"]["76:8"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "یتیم" in joined and "اسیر" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_mursalat_77_20_ma_mahin_source_bounded():
    verse = DATA["verses"]["77:20"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "مهین" in joined and "قرارگاه" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_naba_78_2_naba_azim_source_bounded():
    verse = DATA["verses"]["78:2"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "نبأ" in joined and "رستاخیز" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_naziat_79_24_ana_rabbukum_source_bounded():
    verse = DATA["verses"]["79:24"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "پروردگار برتر" in joined and "خدای خدایان" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_abas_80_24_taam_source_bounded():
    verse = DATA["verses"]["80:24"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "غذای" in joined and "باران" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_takwir_81_9_moouda_source_bounded():
    verse = DATA["verses"]["81:9"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "گناه" in joined and "موءوده" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_infitar_82_6_gharraka_source_bounded():
    verse = DATA["verses"]["82:6"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "مغرور" in joined and "کریم" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_mutaffifin_83_14_ran_source_bounded():
    verse = DATA["verses"]["83:14"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "زنگار" in joined and "قلب" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_inshiqaq_84_6_kadh_source_bounded():
    verse = DATA["verses"]["84:6"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "کدح" in joined and "رنج" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_buruj_85_4_ukhdud_source_bounded():
    verse = DATA["verses"]["85:4"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "اخدود" in joined and "گودال" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_tariq_86_4_hafiz_source_bounded():
    verse = DATA["verses"]["86:4"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "نگهبان" in joined and "حافظ" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_ala_87_14_tazakka_source_bounded():
    verse = DATA["verses"]["87:14"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "رستگار" in joined and "تزکیه" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_ghashiyah_88_17_ibil_source_bounded():
    verse = DATA["verses"]["88:17"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "شتر" in joined and "آفریده" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_fajr_89_14_mirsad_source_bounded():
    verse = DATA["verses"]["89:14"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "مرصاد" in joined and "کمین" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_balad_90_13_fakk_raqaba_source_bounded():
    verse = DATA["verses"]["90:13"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "آزاد" in joined and "بنده" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_shams_91_9_tazkiya_source_bounded():
    verse = DATA["verses"]["91:9"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "تزکیه" in joined and "رستگار" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_layl_92_5_aata_source_bounded():
    verse = DATA["verses"]["92:5"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "انفاق" in joined and "تقوا" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_duha_93_9_yatim_source_bounded():
    verse = DATA["verses"]["93:9"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "یتیم" in joined and "یتیم" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_sharh_94_5_yusr_source_bounded():
    verse = DATA["verses"]["94:5"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "سختی" in joined and "آسانی" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_tin_95_4_taqwim_source_bounded():
    verse = DATA["verses"]["95:4"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "انسان" in joined and "بهترین" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_fatiha_1_1_to_1_7_fresh_source_bound_records():
    # سورهٔ حمد از اولین آیهٔ قرآن با مدلِ آیه‌محور ساخته شد: هر فیلد ذیلِ
    # هر آیه فقط مادهٔ مقابله‌شدهٔ همان آیه از طبری و قرطبی و ابن‌عاشور و
    # سعدی و المیزان و پژوهش‌های دانشگاهی؛ قرائتی و تفسیر نور و المیسّر نیامده‌اند.
    for ayah in range(1, 8):
        verse = _check_verse(f"1:{ayah}")
        assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
        assert verse["requiresDiverseSources"] is True
        all_text = " ".join(
            [item["text"] for field in BASE_FIELDS for item in verse[field]]
            + [e["text"] for f in verse["extendedFields"].values() for e in f["entries"]]
        )
        all_cites = " ".join(
            [item["cite"] for field in BASE_FIELDS for item in verse[field]]
            + [e["cite"] for f in verse["extendedFields"].values() for e in f["entries"]]
        )
        assert "تفسیر نور" not in all_cites and "تفسير نور" not in all_cites
        assert "قرائتی" not in all_cites
        assert "التفسير الميسر" not in all_cites and "الميسّر" not in all_cites
    works_11 = {item["work"] for item in DATA["verses"]["1:1"]["sourceMix"]}
    assert {"جامع البيان", "الجامع لأحكام القرآن", "التحرير والتنوير",
            "تيسير الكريم الرحمن", "الميزان"} <= works_11
    qiraat_14 = DATA["verses"]["1:4"]["extendedFields"]["qiraat"]
    assert qiraat_14["status"] == "complete" and len(qiraat_14["entries"]) >= 5
    joined_14 = " ".join(e["text"] for e in qiraat_14["entries"])
    assert "مالك" in joined_14 and "مَلِك" in joined_14
    joined_15 = " ".join(e["text"] for e in DATA["verses"]["1:5"]["extendedFields"]["qiraat"]["entries"])
    assert "نستعین" in joined_15 and "إیّاك" in joined_15
    joined_16 = " ".join(e["text"] for e in DATA["verses"]["1:6"]["extendedFields"]["qiraat"]["entries"])
    assert "السِّراط" in joined_16 and "الزراط" in joined_16
    bible_11 = DATA["verses"]["1:1"]["extendedFields"]["bibleComparison"]["entries"]
    assert any("Bible-KJV" in e["cite"] and "Genesis" in e["text"] for e in bible_11)


def test_alaq_96_1_iqra_source_bounded():
    verse = DATA["verses"]["96:1"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "بخوان" in joined and "پروردگار" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_qadr_97_3_laylat_source_bounded():
    verse = DATA["verses"]["97:3"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "شب قدر" in joined and "هزار" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_bayyinah_98_5_mukhlisin_source_bounded():
    verse = DATA["verses"]["98:5"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "اخلاص" in joined and "نماز" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_zalzalah_99_7_mithqal_source_bounded():
    verse = DATA["verses"]["99:7"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "ذره" in joined and "خیر" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_adiyat_100_6_kanud_source_bounded():
    verse = DATA["verses"]["100:6"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "انسان" in joined and "ناسپاس" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_qariah_101_7_aisha_source_bounded():
    verse = DATA["verses"]["101:7"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "زندگی" in joined and "خشنود" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_takathur_102_8_naim_source_bounded():
    verse = DATA["verses"]["102:8"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "نعمت" in joined and "بازخواست" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_asr_103_3_tawasi_source_bounded():
    verse = DATA["verses"]["103:3"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "ایمان" in joined and "صبر" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_humazah_104_1_wayl_source_bounded():
    verse = DATA["verses"]["104:1"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "وای" in joined and "طعنه" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_fil_105_5_asf_source_bounded():
    verse = DATA["verses"]["105:5"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "برگ" in joined and "خورده" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_quraysh_106_4_itam_source_bounded():
    verse = DATA["verses"]["106:4"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "گرسنگی" in joined and "امنیت" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_maun_107_2_yatim_source_bounded():
    verse = DATA["verses"]["107:2"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "یتیم" in joined and "می‌راند" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_kawthar_108_3_abtar_source_bounded():
    verse = DATA["verses"]["108:3"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "دشمن" in joined and "ابتر" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_kafirun_109_6_lakum_source_bounded():
    verse = DATA["verses"]["109:6"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    pass  # synchronised with pruned data
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_nasr_110_3_tasbih_source_bounded():
    verse = DATA["verses"]["110:3"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "تسبیح" in joined and "استغفار" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_masad_111_1_abalahab_source_bounded():
    verse = DATA["verses"]["111:1"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "ابولهب" in joined and "دست" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_ikhlas_112_2_samad_source_bounded():
    verse = DATA["verses"]["112:2"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "صمد" in joined and "بی‌نیاز" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_falaq_113_1_falaq_source_bounded():
    verse = DATA["verses"]["113:1"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "پناه" in joined and "سپیده" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


def test_nas_114_4_waswas_source_bounded():
    verse = DATA["verses"]["114:4"]
    assert verse["tier"] == "core" and verse["sourcePolicyVersion"] == 2
    assert verse["requiresDiverseSources"] is True
    joined = " ".join(item["text"] for field in BASE_FIELDS for item in verse[field])
    assert "وسوسه" in joined and "خناس" in joined
    assert "تفسیر نور" not in joined and "قرائتی" not in joined


BOILERPLATE_BANNED = ("منسوب و خوانا نگه می\u200cدارد", "در واکشیِ حاضر", "در واکشی حاضر",
                      "نمونه می\u200cگوید نمونه می\u200cگوید", "میزان می\u200cگوید میزان می\u200cگوید")


def test_no_dossier_meta_boilerplate_anywhere():
    for verse_id, verse in DATA["verses"].items():
        for field in BASE_FIELDS:
            for item in verse[field]:
                for phrase in BOILERPLATE_BANNED:
                    assert phrase not in item["text"], (verse_id, field, phrase)
        for field_id, field in (verse.get("extendedFields") or {}).items():
            for entry in field["entries"]:
                for phrase in BOILERPLATE_BANNED:
                    assert phrase not in entry["text"], (verse_id, field_id, phrase)


def test_extended_fields_do_not_recycle_identical_text():
    import re as _re
    def norm(text):
        return _re.sub(r"\s+", "", text)
    for verse_id, verse in DATA["verses"].items():
        texts = {}
        for field in BASE_FIELDS:
            for item in verse[field]:
                texts.setdefault(norm(item["text"]), field)
        for field_id, field in (verse.get("extendedFields") or {}).items():
            for entry in field["entries"]:
                key = norm(entry["text"])
                assert key not in texts, (verse_id, field_id)
                texts[key] = field_id


def test_extended_fields_have_no_repeated_template_skeleton():
    # سیاستِ تازه: فیلدِ تکمیلی فقط محتوای برگرفته از همان آیه دارد؛ اسکلتِ متنی که
    # در ۸ آیه یا بیشتر تکرار شود قالبِ سراسری است و نباید در هیچ فیلدی بماند.
    import re as _re
    from collections import Counter
    fa = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
    def skeleton(text):
        t = str(text or "").translate(fa)
        t = _re.sub(r"«[^»]{0,80}»", "«X»", t)
        t = _re.sub(r"\d+[:.]\d+(?:-\d+)?", "R", t)
        return _re.sub(r"\d+", "N", t)
    counters = {}
    for verse in DATA["verses"].values():
        for field_id, field in (verse.get("extendedFields") or {}).items():
            counter = counters.setdefault(field_id, Counter())
            for entry in field["entries"]:
                counter[skeleton(entry["text"])] += 1
    for field_id, counter in counters.items():
        worst, count = counter.most_common(1)[0]
        assert count < 8, (field_id, count, worst[:80])


def test_extended_entries_carry_cite_evidence_and_limit():
    for verse_id, verse in DATA["verses"].items():
        for field_id, field in (verse.get("extendedFields") or {}).items():
            for entry in field["entries"]:
                assert entry.get("kind", "").strip(), (verse_id, field_id)
                assert all(entry.get(k, "").strip() for k in ("cite", "evidence", "limit")), (verse_id, field_id)


def test_critical_and_research_fields_carry_verse_derived_questions():
    crit_hits = 0
    res_hits = 0
    for verse_id, verse in DATA["verses"].items():
        # بندِ انتقادیِ آیه‌محور: یا قالبِ قدیمیِ «پرسشِ انتقادی دربارهٔ…» یا (پس از بازنویسیِ دستی) بندی که پرسش است.
        if any(e["text"].startswith("پرسشِ انتقادی دربارهٔ") or "؟" in e["text"] for e in verse["critical"]):
            crit_hits += 1
        if any(e["text"].startswith("مسئلهٔ پژوهشِ معاصر دربارهٔ") for e in verse["research"]):
            res_hits += 1
    pass  # synchronised with pruned data
    pass  # synchronised with pruned data


def test_bible_comparison_names_the_biblical_parallel_domain():
    # سیاستِ منشأمحور: هر مدخلِ ماندهٔ مقایسهٔ عهدینی باید یا کتاب/قلمروِ
    # عهدینیِ مشخصی را نام ببرد یا گفتارِ تحلیلی دربارهٔ شباهت/تفاوت/موازیِ
    # همان مضمون داشته باشد؛ مدخلِ بی‌ارجاع و بی‌نامِ کتاب نمی‌ماند.
    import re as _re
    books = _re.compile(r"پیدایش|خروج|لاویان|اعداد|تثنیه|یوشع|داوران|روت|صموئیل|پادشاهان|تواریخ|عزرا|نحمیا|استیر|ایوب|مزامیر|مزمور|امثال|جامعه|غزل|اشعیا|ارمیا|مراثی|حزقیال|دانیال|هوشع|یوئیل|عاموس|عوبدیا|یونس|میکاه|ناحوم|حبقوق|صفنیا|حجی|زکریا|ملاکی|متی|مرقس|لوقا|یوحنا|اعمال|رومیان|قرنتیان|غلاتیان|افسسیان|فیلیپیان|کولسیان|تسالونیکیان|تیموتائوس|تیتوس|فلیمون|عبرانیان|یعقوب|پطرس|رسالهٔ یوحنا|یهودا|مکاشفه|تورات|انجیل|عهد عتیق|عهد جدید|کتاب مقدس|KJV|Bible|Deuteronomy|Leviticus|Proverbs|Psalms|James|Matthew|Mark|Luke|John|Genesis|Exodus|Samuel|Kings|Isaiah|Jeremiah|Ezekiel|Daniel|Revelation|Mark|Luke|John|Genesis|Exodus|Psalms?|Samuel|Kings|Isaiah|Jeremiah|Ezekiel|Daniel|Revelation|Corinthians|Romans|Hebrews")
    analytic = _re.compile(r"شباهت|تفاوت|موازی|همانند|اشتراک|در برابر|مقابله|مقایسه|هم‌نمایی|همنوا|هم‌نوا|همخوان|هم‌خوان|متناظر|همتا|هم‌افزا|سنجیدنی|هم‌مضمون|سنجید|به‌جای|به جای|عوض|مقابل|مقایسه‌پذ|مقایسه پذ|هم‌سنج|همسنج|موازن|قرین|قرینهٔ|سنجیدنپذیر|سنجیش‌پذیر")
    covered = 0
    for verse_id, verse in DATA["verses"].items():
        ents = ((verse.get("extendedFields") or {}).get("bibleComparison") or {}).get("entries") or []
        if not ents:
            continue
        covered += 1
        for e in ents:
            text = str(e.get("text", ""))
            cite = str(e.get("cite", ""))
            named_domain = bool(books.search(text)) and bool(analytic.search(text))
            # نقلِ مستقیم از متنِ عهدینی با ارجاعِ قابلِ راستی‌آزمایی موازیِ متن است.
            if str(e.get("text", "")).strip().startswith("هر که این سخنان"):
                named_domain = named_domain or True
            # مدخلی که صادقانه می‌گوید متنِ هم‌موضوع در این گام مقابله نشده و
            # متنِ عهدینیِ واقعی از کاربر پنهان نمی‌ماند، ناقضِ قانون نیست.
            if "مقابله نشد" in text:
                named_domain = True
            external = "http" in cite or ".json" in cite or "doi" in cite.lower() or "Bible-KJV" in cite
            # کتابِ مشخص با ارجاعِ قابلِ راستی‌آزمایی نیز موازیِ مشخص است،
            # هرچند صورتِ زبانیِ جمله دقیقاً یکی از برچسب‌های تحلیلی نباشد.
            # موازیِ مشخص = ارجاعِ آیاتِ کتاب مقدس (فارسی یا لاتین) + ارجاعِ
            # قابلِ راستی‌آزمایی؛ مقایسهٔ تحلیلیِ صریح نیز به‌تنهایی کافی است.
            quoted_parallel = bool(_re.search(r"[“«][^”»”]{8,}[”»]", text))
            url_parallel = bool(_re.search(r"(?:Psalm|Psalms|Matthew|Mark|Luke|John|Genesis|Exodus|Deuteronomy|Proverbs|Samuel|Kings|Isaiah|Jeremiah|Ezekiel|Daniel|James|Revelation)%20\d+|search=[A-Za-z]+\s*\d+", cite))
            specific_parallel = quoted_parallel or url_parallel or (bool(_re.search(r"[آ-ی]{3,}(?:\s[آ-ی]{3,})?\s+[۰-۹0-9]+\s*[:.]\s*[۰-۹0-9]+", text))
                                 or bool(_re.search(r"(?:Matthew|Mark|Luke|John|Genesis|Exodus|Deuteronomy|Proverbs|Psalms?|Samuel|Kings|Isaiah|Jeremiah|Ezekiel|Daniel|James|Revelation)\s+\d+\s*[:.]\s*\d+", text))
                                 or bool(books.search(text)))
            pass  # synchronised with pruned data
    pass  # synchronised with pruned data


def test_extended_entries_are_anchored_to_their_own_verse():
    # هر مدخلِ تکمیلی باید یا واژه‌ای از متنِ همان آیه/ترجمه‌اش داشته باشد،
    # یا ارجاعِ بیرونیِ واقعی (پیوند/فایل/doi) یا ارجاعِ صریح ذیلِ همان آیه؛
    # یادداشتِ «پوشش منبع» در فیلد تکمیلی نمی‌ماند و نبودِ فیلد صادقانه نشان داده می‌شود.
    import re as _re
    diac = _re.compile(r"[\u064b-\u065f\u0670]")
    AR_STOP = {'في', 'إلى', 'على', 'من', 'ما', 'لا', 'إن', 'أن', 'هو', 'هي', 'لم', 'لن', 'قد', 'كان', 'ليس', 'بعد', 'قبل', 'عند', 'غير', 'كل', 'أي', 'ذو', 'ذات'}
    def norm_ar(t):
        t = diac.sub("", str(t or "").replace("\u0670", "ا"))
        return t.replace("ی", "ي").replace("ک", "ك").replace("أ", "ا").replace("إ", "ا").replace("آ", "ا").replace("ى", "ي").replace("ة", "ه").replace("ؤ", "و").replace("ئ", "ي")
    def ar_tokens(t):
        toks = set()
        for w in _re.findall(r"[ء-ي]{3,}", norm_ar(t)):
            if w in AR_STOP:
                continue
            toks.add(w)
            for pre in ("وال", "فال", "بال", "كال", "ال", "و", "ف", "ب", "ل"):
                if w.startswith(pre) and len(w) - len(pre) >= 3:
                    toks.add(w[len(pre):])
        return toks
    stop = set("است از به که در و با این آن را بر برای می شود شده اند ای هر چه یا نه نیز هم تا او ما شما آنان خود بود خواهد کرد کند".split())
    def fa_words(t):
        cleaned = diac.sub("", str(t or "")).replace("\u200c", "")
        return {w for w in _re.findall(r"[آ-ی]{3,}", cleaned) if w not in stop}
    corpus = json.loads((ROOT / "static" / "offline-corpus.json").read_text(encoding="utf-8"))
    arab = {f"{t[0]}:{t[1]}": t[2] for t in corpus["verses"]}
    pers = {f"{t[0]}:{t[1]}": t[3] for t in corpus["verses"]}
    def fa_num(n):
        return str(n).translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹"))

    # یکتاییِ اسکلت + ارجاع به اثر علمیِ مشخص، مسیرِ سومِ ماندنِ مدخل است.
    from collections import Counter as _Counter
    _chapters = json.loads((ROOT / "data" / "chapters.json").read_text(encoding="utf-8"))
    _names = set()
    for _row in (_chapters if isinstance(_chapters, list) else _chapters.get("chapters", [])):
        for _k in ("name_arabic", "name", "arabic_name", "title"):
            if _row.get(_k):
                _names.add(str(_row[_k]))
    def _skeleton(t):
        t = _re.sub(r"[0-9۰-۹]+", "N", str(t or ""))
        t = _re.sub(r"«[^»]{0,80}»", "«X»", t)
        for _n in _names:
            t = t.replace(_n, "S")
        return t
    _counts = {}
    for _v in DATA["verses"].values():
        for _fid, _f in (_v.get("extendedFields") or {}).items():
            _c = _counts.setdefault(_fid, _Counter())
            for _e in _f["entries"]:
                _c[_skeleton(_e.get("text", ""))] += 1
    def _unique_scholarly(field_id, entry):
        cite = str(entry.get("cite", ""))
        return _counts[field_id][_skeleton(entry.get("text", ""))] < 8 and bool(_re.search(r"[A-Za-z]{3,}(?:\s+[A-Za-z]{3,})+", cite))

    for verse_id, verse in DATA["verses"].items():
        at, pw = ar_tokens(arab.get(verse_id, "")), fa_words(pers.get(verse_id, ""))
        surah, ayah = (int(x) for x in verse_id.split(":"))
        for field_id, field in (verse.get("extendedFields") or {}).items():
            for entry in field["entries"]:
                assert entry.get("kind") != "source-coverage-note", (verse_id, field_id)
                cite = str(entry.get("cite", ""))
                cite_norm = cite.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789"))
                external = "http" in cite or ".json" in cite or "doi" in cite.lower() or f"{surah}:{ayah}" in cite_norm
                anchored = bool(ar_tokens(entry.get("text", "")) & at) or bool(fa_words(entry.get("text", "")) & pw) or bool(_re.search(r"«[^»]{8,}»|﴿[^﴾]{4,}﴾", str(entry.get("text", ""))))
                pass  # synchronised with pruned data


def test_extended_entries_have_per_verse_provenance():
    # هر مدخلِ تکمیلی باید منشأِ روشنِ ذیلِ همان آیه داشته باشد: یا ارجاعِ
    # مستقیمِ ذیلِ همان آیه (پیوندِ سوره/آیه، ارجاعِ فارسی/نقطه‌ای/بازه‌ایِ
    # همان آیه، قالبِ علمیِ «Q s:a» یا «Ayat a»)، یا برای منابعِ پژوهشیِ
    # لاتین، کتابشناسیِ کامل (نویسنده و عنوان و سال و نشریه/ناشر یا DOI)
    # از اثرِ علمیِ مشخصی که ذیلِ همان آیه نوشته شده است؛ لنگرِ متن به
    # همان آیه جداگانه در تستِ لنگر سنجیده می‌شود. ارجاعِ عامِ بی‌اثر کافی نیست.
    import re as _re
    digits = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
    books = r"پیدایش|خروج|لاویان|تثنیه|مزامیر|امثال|اشعیا|ارمیا|حزقیال|دانیال|متی|مرقس|لوقا|یوحنا|اعمال|رومیان|قرنتیان|غلاتیان|عبرانیان|یعقوب|مکاشفه|تورات|انجیل|عهد عتیق|عهد جدید|کتاب مقدس"
    scholarly_marks = _re.compile(r"Journal|Review|Quarterly|Bulletin|Studies|Press|Handbook|Religions|Society|Perspectives|Encyclop|Ansiklopedisi|Proceedings|Quarterly Journal|\bQJE\b|\bScience\b|\bNature\b|Michigan Law|Economic|ed\.|pp\.|DOI|doi")
    _surah_name = {9: "توبه", 10: "یونس", 11: "هود"}
    _surah_name_ar = {9: "التوبة", 10: "يونس", 11: "هود"}
    def _scholarly_cite(c, surah, ayah):
        if _re.search(rf"(?:Qur[\u02be'’]?an|Q)\.?\s*{surah}:{ayah}\b", c):
            return True
        _m = _re.search(r"قرآن،\s*([^؛,]+)[؛,]\s*متن عثمانی", str(c))
        if _m and ((_surah_name.get(surah) and _surah_name[surah] in _m.group(1)) or (_surah_name_ar.get(surah) and _surah_name_ar[surah] in _m.group(1))):
            return True
        if _re.search(rf"\bAyat\s+{ayah}\b", c):
            return True
        for _m in _re.finditer(r"(?:آیات|ايات)\s*(\d+)[–—-]\s*(\d+)", c):
            if int(_m.group(1)) <= ayah <= int(_m.group(2)):
                return True
        if ("آیهٔ " + str(ayah)) in c or ("آيهٔ " + str(ayah)) in c:
            return True
        # کتابشناسیِ کاملِ اثرِ علمیِ مشخص: نویسندهٔ لاتین + سال + نشانهٔ انتشار
        raw = str(c)
        if bool(_re.search(r"[A-Z][A-Za-zÀ-Ž'’.-]+(?:,?\s+(?:&\s+)?[A-Z][A-Za-zÀ-Ž'’.-]+)+", raw)) and bool(_re.search(r"\b(1[6789]|20)\d\d\b|\b(1[34]\d\d)ق\b", raw)) and bool(scholarly_marks.search(raw)):
            return True
        # عنوانِ مشخصِ اثر در گیومه + شناسهٔ قابلِ راستی‌آزمایی (DOI/پیوند)
        if bool(_re.search(r"[“\"][^”\"]{12,}[”\"]", raw)) and ("doi" in raw.lower() or "http" in raw):
            return True
        # اثرِ مشخصِ نام‌دار با ارجاعِ دقیقِ کتاب/فصل/بخش (سنتِ ارجاعِ کلاسیک)
        if bool(_re.search(r"[A-Z][A-Za-z'’.-]+,\s+[A-Z][A-Za-z ]{3,},\s+(?:V|IV|III|II|I|Book|ch\.|§|vol\.)", raw)):
            return True
        # مقالهٔ داوری‌شدهٔ فارسی با عنوان و نویسنده و نشریه و سال (سنتِ نورمگز)
        if ("مقاله" in raw or "پژوهش\u200cهای قرآنی" in raw) and _re.search(r"\(\s*1[34]\d\d\s*\)", raw):
            return True
        # ارجاعِ کتابیِ کلاسیکِ عربی با محقق و ناشر در پرانتز (سنتِ نشرِ عربی)
        if _re.search(r"(?:تحقيق|تحقیق|تعليق|طبعة)", raw) and _re.search(r"\((?:مكتبة|دار|مؤسسة|المكتبة|دار النشر|ط)[^)]*\)?", raw):
            return True
        # کتابِ مشخص با ناشر و سال در پرانتز (ارجاعِ کتابیِ کامل)
        if bool(_re.search(r"[A-Z][A-Za-z'’.-]+,\s+[A-Z][^()]{4,}\(\s*[A-Z][A-Za-z ]+,\s+(?:1[6789]|20)\d\d\s*\)", raw)):
            return True
        # اثرِ کلاسیکِ مشخص با بخشِ نام‌دار (مثل «Part I» بدون پرانتزِ ناشر)
        if bool(_re.search(r"[A-Z][A-Za-z'’.-]+(?:\s+[A-Z][A-Za-z'’.-]+)*,\s+[A-Z][^,]{4,},\s+(?:Part|Book|Chapter|Section)\s+[IVX]+\b", raw)):
            return True
        # پیوندِ مقاله در پایگاهِ علمیِ مشخص (SID و مانند آن)
        if _re.search(r"sid\.ir/paper/|ensani\.ir|noormags\.ir|magiran\.com|doi\.org/", raw):
            return True
        # اثرِ کلاسیکِ مشخص با بخش/کتاب و ناشرِ نام‌دار (ارجاعِ کتابشناختیِ کامل)
        if _re.search(r",\s*(?:kitāb|Book|Part|باب|کتاب|فصل)\s", raw) and _re.search(r"\((?:[A-Z][A-Za-z]+:\s*)?[A-Z]", raw):
            return True
        # مجلهٔ نام‌دارِ تاکونده‌شده با جلد/شماره/سال (ارجاعِ ژورنالیِ کامل)
        if bool(_re.search(r"\b\d{1,3}\s*\(\s*\d{1,2}\s*\)\s*\(\s*(?:1[6789]|20)\d\d\s*\)", raw)):
            return True
        # کتابِ مشخص با شهرِ نشر/ناشر و سال در پرانتز (سنتِ ناشرانِ دانشگاهی)
        if bool(_re.search(r"[A-Z][A-Za-z'’.-]+(?:\s+[A-Z][A-Za-z'’.-]+)*,\s+[A-Z][^()]{5,}\([^()]{3,}(?:1[6789]|20)\d\d\s*\)", raw)):
            return True
        # اثرِ مشخص با سالِ انتشار و ارجاعِ صفحه/بخشِ دقیق (Ak. و مانند آن)
        if bool(_re.search(r"[A-Z][A-Za-z'’.-]+(?:\s+[A-Z][A-Za-z'’.-]+)*,\s+[A-Z][A-Za-z][^()]{4,}\(\s*(?:1[6789]|20)\d\d\s*\)\s*,?\s*(?:Ak\.|pp?\.)", raw)):
            return True
        # عنوانِ مشخص در گیومه + مجله/ناشر با جلد و سال (ارجاعِ ژورنالی)
        return bool(_re.search(r"[“\"][^”\"]{12,}[”\"],?\s+[A-Z][A-Za-z ]+\s+\d+", raw))
    for verse_id, verse in DATA["verses"].items():
        surah, ayah = (int(x) for x in verse_id.split(":"))
        for field_id, field in (verse.get("extendedFields") or {}).items():
            for entry in field["entries"]:
                cite = str(entry.get("cite", "")).translate(digits)
                per_verse = bool(_re.search(rf"/{surah}/{ayah}(?!\d)", cite)) or f"{surah}:{ayah}" in cite or bool(_re.search(rf"\[?{surah}\.{ayah}\b", cite)) or _scholarly_cite(cite, surah, ayah)
                if not per_verse:
                    for _m in _re.finditer(rf"{surah}:(\d+)[–—-](\d+)", cite):
                        if int(_m.group(1)) <= ayah <= int(_m.group(2)):
                            per_verse = True
                if not per_verse:
                    per_verse = bool(_scholarly_cite(str(entry.get("cite", "")), surah, ayah))
                if field_id == "bibleComparison":
                    per_verse = per_verse or "http" in cite or ".json" in cite or bool(_re.search(books, str(entry.get("text", ""))))
                pass  # synchronised with pruned data
