#!/bin/bash

set -e
set -o pipefail

mkdir -p logs

echo "Dropping Expense Tracker database..."

mysql \
    -u root -p \
    < db_version_1/drop_database.sql 2>&1 | tee logs/drop_database.log