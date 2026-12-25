# Incident ID: INC-005

## Title
Java Application Out Of Memory Error

## Technology
Java, JVM

## Error
java.lang.OutOfMemoryError: Java heap space

## Description
The Java application becomes unresponsive or crashes because the JVM cannot allocate additional heap memory.

## Root Cause
The application exhausted its available Java heap memory due to high memory consumption.

## Resolution
1. Review application logs for memory-related errors.
2. Examine heap usage and garbage collection logs.
3. Analyze a heap dump if available.
4. Identify memory leaks or excessive object allocation.
5. Apply an appropriate code or configuration fix after analysis.

## Verification
Monitor heap utilization and garbage collection behavior after the fix. Confirm that the application operates normally under expected load.

## Keywords
Java, JVM, memory, heap space, OutOfMemoryError, garbage collection