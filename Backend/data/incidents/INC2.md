# Incident ID: INC-002

## Title
Linux Server Disk Space Full

## Technology
Linux

## Error
No space left on device

## Description
The application server is unable to write new files because the filesystem has reached its storage capacity.

## Root Cause
Large log files and temporary files consumed the available disk space.

## Resolution
1. Check filesystem utilization using df -h.
2. Identify large directories using du -sh.
3. Review old log files and temporary files.
4. Remove or archive files only after confirming retention policies and ownership.
5. Configure log rotation if required.

## Verification
Run df -h again and verify that sufficient disk space is available. Confirm that the application can write files.

## Keywords
Linux, disk space, storage, filesystem, logs, server