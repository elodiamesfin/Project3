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
    -h "${MYSQL_HOST:-127.0.0.1}" \
    -P "${MYSQL_TCP_PORT:-8889}" \
    -u root -p \
    < db_version_1/create_database.sql 2>&1 | tee logs/create_database.log

mysql \
    -h "${MYSQL_HOST:-127.0.0.1}" \
    -P "${MYSQL_TCP_PORT:-8889}" \
    -u root -p \
    < db_version_1/create_tables.sql 2>&1 | tee logs/create_tables.log