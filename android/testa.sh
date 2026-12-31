#!/bin/bash
cd "$(dirname "$0")"; python3 testa.py > saida/log.txt 2>&1; exit 0
