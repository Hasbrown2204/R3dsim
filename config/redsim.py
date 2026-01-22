#!/usr/bin/env python3
"""
RedSim – Red Team Simulation Framework
Author: Mizwar Adiarsa
Purpose: Bug Bounty & Red Team Portfolio Tool
"""

import argparse
import sys
import os
from datetime import datetime

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from core.logger import RedSimLogger
from modules.recon import run_recon
from modules.vuln import run_vuln_scan
from modules.attack_sim import run_attack_sim
from reports.generator import generate_reports


BANNER = """
██████╗ ███████╗██████╗ ███████╗██╗███╗   ███╗
██╔══██╗██╔════╝██╔══██╗██╔════╝██║████╗ ████║
██████╔╝█████╗  ██║  ██║███████╗██║██╔████╔██║
██╔══██╗██╔══╝  ██║  ██║╚════██║██║██║╚██╔╝██║
██║  ██║███████╗██████╔╝███████║██║██║ ╚═╝ ██║
╚═╝  ╚═╝╚══════╝╚═════╝ ╚══════╝╚═╝╚═╝
Red Team Simulation Framework
"""

# =====================================================
# DAY 1 – MONDAY
# CORE ARCHITECTURE & CLI
# =====================================================

def parse_args():
    parser = argparse.ArgumentParser(description="RedSim – Red Team Simulation Tool")
    parser.add_argument("-t", "--target", required=True, help="Target domain or IP")
    parser.add_argument("-m", "--mode", choices=["recon", "vuln", "attack", "full"], default="full")
    parser.add_argument("-o", "--output", default="./output")
    return parser.parse_args()


def main():
    args = parse_args()
    print(BANNER)

    logger = RedSimLogger(args.target)

    print(f"[+] Target : {args.target}")
    print(f"[+] Mode   : {args.mode}")

    recon_data = {}
    vuln_data = {}
    attack_data = {}

    start_time = datetime.now()

    # =====================================================
    # DAY 2 – TUESDAY
    # RECONNAISSANCE PHASE
    # =====================================================
    if args.mode in ["recon", "full"]:
        print("\n[*] Reconnaissance Phase")
        recon_data = run_recon(args.target, logger)

    # =====================================================
    # DAY 3 – WEDNESDAY
    # MISCONFIGURATION & AUTH SURFACE
    # =====================================================
    if args.mode in ["vuln", "full"]:
        print("\n[*] Vulnerability Discovery Phase")
        vuln_data = run_vuln_scan(args.target, logger)

    # =====================================================
    # DAY 4 – THURSDAY
    # ATTACK PATH SIMULATION
    # =====================================================
    if args.mode in ["attack", "full"]:
        print("\n[*] Attack Path Simulation Phase")
        attack_data = run_attack_sim(args.target, recon_data, vuln_data, logger)

    duration = (datetime.now() - start_time).seconds

    # =====================================================
    # REPORTING
    # =====================================================
    generate_reports(
        target=args.target,
        recon=recon_data,
        vuln=vuln_data,
        attack=attack_data,
        duration=duration,
        output_dir=args.output
    )

    print("\n[✓] Assessment completed successfully")


if __name__ == "__main__":
    main()