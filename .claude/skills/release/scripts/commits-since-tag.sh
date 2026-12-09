#!/bin/bash
git log --oneline "$(git describe --tags --abbrev=0 --match 'v*')"..HEAD
