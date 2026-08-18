#!/bin/bash

read -p "Enter the IP address to scan: " IP
read -p "Enter the NSE script name: " SCRIPT

echo "Running nmap scan on $IP with script: $SCRIPT"

sudo nmap --script "$SCRIPT" "$IP"