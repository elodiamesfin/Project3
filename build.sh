#!/bin/bash

# Based on Chapter 11: A Bash Build Script
# Computer Scripting Techniques with Python Refer to the Book
# Example 11.1 - Baseline build.sh Script
# Adapted for Project 3: Expense Tracker with MySQL

# Global Constants
declare -r SRC_DIR="src"
declare -r TESTS_DIR="tests"
declare -r DOCS_DIR="docs"
declare -r DATABASE_DIR="database"

# Required Tools
declare -r TOOLS="git python3 pipenv mysql"

# Global Variables
declare _confirm=1

check_tools() {
    echo "Checking for required tools..."
    for tool in $TOOLS
    do
        command -v $tool &> /dev/null && \
        ([ $_confirm -eq 1 ] && echo "$tool: OK" || true) || \
        (echo "$tool: MISSING"; exit 1);
    done
}

display_usage() {
    echo
    echo "Usage:"
    echo "  ./build.sh --help"
    echo "  ./build.sh --checktools"
    echo "  ./build.sh --install"
    echo "  ./build.sh --runmain"
    echo "  ./build.sh --runtests"
    echo "  ./build.sh --docstrings"
    echo "  ./build.sh --initialize-database"
    echo
}

default_action() {
    check_tools
    display_usage
}

runtests() {
    pipenv run pytest $TESTS_DIR/
}

runmain() {
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        pipenv run python3 $SRC_DIR/main.py
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        pipenv run python3 $SRC_DIR/main.py
    elif [[ "$OSTYPE" == "msys"* ]]; then
        pipenv run python $SRC_DIR/main.py
    else
        echo "Unknown execution environment."
        echo "Edit build.sh and add your os type to the runmain() method"
    fi
}

install() {
    pipenv install --dev
    pipenv install
}

check_doc_strings() {
    pipenv run pydocstyle -v $SRC_DIR/
}

initialize_database() {
    pushd "$DATABASE_DIR" || return 1

    bash drop_database.sh && bash initialize_database.sh
    local status=$?

    popd
    return "$status"
}

process_arguments() {
    case $1 in
        --help)
            display_usage
            ;;
        --checktools)
            check_tools
            ;;
        --runtests)
            runtests
            ;;
        --runmain)
            runmain
            ;;
        --install)
            install
            ;;
        --docstrings)
            check_doc_strings
            ;;
        --initialize-database)
            initialize_database
            ;;
        *)
            default_action
            ;;
    esac
}

main() {
    process_arguments "$1"
}

# Call main() with all command-line arguments
main "$@"
