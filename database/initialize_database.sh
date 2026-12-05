#!/bin/bash

# Create logs directory if not there
echo 'Creating logs directory if it does not already exist...'
mkdir -p logs

echo 'Deleting old log files if they exist...'
rm -f logs/*

d=$(date)
echo $d

# Create Database Version 1
echo "Running DB Version 1 Scripts..."

/Applications/MAMP/Library/bin/mysql80/bin/mysql \
    -u root -p \
    --socket=/Applications/MAMP/tmp/mysql/mysql.sock \
    < db_version_1/create_database.sql 2>&1 | tee logs/create_database.log

/Applications/MAMP/Library/bin/mysql80/bin/mysql \
    -u root -p \
    --socket=/Applications/MAMP/tmp/mysql/mysql.sock \
    < db_version_1/create_tables.sql 2>&1 | tee logs/create_tables.log