#!/bin/bash

set -e
set -o pipefail

# Create logs directory if not there
echo 'Creating logs directory if it does not already exist...'
mkdir -p logs

echo 'Deleting old initialization log files if they exist...'
rm -f logs/create_database.log logs/create_tables.log

d=$(date)
echo $d

# Create Database Version 1
echo "Running DB Version 1 Scripts..."

mysql \
    -u root -p \
    < db_version_1/create_database.sql 2>&1 | tee logs/create_database.log

mysql \
    -u root -p \
    < db_version_1/create_tables.sql 2>&1 | tee logs/create_tables.log