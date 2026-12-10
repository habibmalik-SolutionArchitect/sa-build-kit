#!/usr/bin/env python3
"""Point P01 outputs at the reordered syllabus (10 December 2026).

Every cross-reference in P01 to a phase or topic whose number changed, plus the
three pointer fixes: SSH to P06-T03, password storage to P06-T01, managed
identity to P04-T07. Each replacement must match exactly once. Lab image names
(p04lab, p05lab, ...) are local to their pages and are not touched.

Usage: python3 tools/apply_reorder_2026_12_10_p01.py   (run from the repo root)
"""
from pathlib import Path

D = Path("project/p01")
E = D / "end-of-phase"
EDITS = {
    D / "p01-t02-data-representation-and-units.html": [
        ("copy files to a remote server (P05)", "copy files to a remote server (SSH keys and certificates: P06-T03)"),
    ],
    D / "p01-t03-operating-systems-processes-and-services.html": [
        ("or through the platform's secret store (P05)", "or through the platform's secret store (P04-T11)"),
        ("or a secret store (P05)", "or a secret store (P04-T11)"),
    ],
    D / "p01-t04-virtualisation-and-containers.html": [
        ("P06-T07 covers building and publishing", "P07-T07 covers building and publishing"),
        ("is covered in P06-T08,", "is covered in P07-T08,"),
        ("P04-T02 and P04-T09 compare the hosting", "P04-T02 and P04-T10 compare the hosting"),
        ("P06-T07 covers digest pinning", "P07-T07 covers digest pinning"),
    ],
    D / "p01-t06-ip-addressing-subnets-and-address-planning.html": [
        ("AKS (Azure Kubernetes Service, P06)", "AKS (Azure Kubernetes Service, P07)"),
    ],
    D / "p01-t07-routing-nat-firewalls-and-segmentation.html": [
        ("P04-T07 builds them for real.", "P04-T08 builds them for real."),
    ],
    D / "p01-t09-reading-network-failures.html": [
        ("a matter for the security design (P05)", "a matter for the security design (P06)"),
    ],
    D / "p01-t10-hybrid-connectivity.html": [
        ("encryption and strong identity (P05)", "encryption and strong identity (P06)"),
    ],
    D / "p01-t11-dns.html": [
        ("Private endpoints (P04-T08)", "Private endpoints (P04-T09)"),
        ("describing resources as code (P06-T04)", "describing resources as code (P07-T04)"),
        ("with the services adopted (P04-T08)", "with the services adopted (P04-T09)"),
    ],
    D / "p01-t12-http.html": [
        ("a credential that grants whoever holds it access (P05)", "a credential that grants whoever holds it access (P06-T01)"),
        ("sends a token issued by an identity provider (P05)", "sends a token issued by an identity provider (P06-T01)"),
    ],
    D / "p01-t13-tls-certificates-and-public-key-cryptography.html": [
        ("Passwords need slow, salted algorithms designed for the job, covered with identity in P05.",
         "Passwords need slow, salted algorithms designed for the job (Argon2id, scrypt, bcrypt, PBKDF2), covered with sign-in in P06-T01, which also explains why handing sign-in to an identity provider is usually better than storing passwords at all."),
        ("That still needs authorisation (P05)", "That still needs authorisation (P06)"),
        ("reads it with a managed identity (P05)", "reads it with a managed identity (P04-T07)"),
    ],
    D / "p01-t13-tls-certificates-and-public-key-cryptography-questions.html": [
        ("Passwords need slow, salted algorithms designed for the job (P05).", "Passwords need slow, salted algorithms designed for the job (P06-T01)."),
        ("Authorisation is still needed (P05).", "Authorisation is still needed (P06)."),
    ],
    E / "p01-interrogations-key.html": [
        ("input validation and the threat model (P05)", "input validation and the threat model (P06)"),
    ],
    E / "p01-tickets-key.html": [
        ("Listed as residual risks in the threat model (P05)", "Listed as residual risks in the threat model (P06)"),
    ],
    E / "p01-whiteboards.html": [
        ("full whiteboard sessions start in P07", "full whiteboard sessions start in P05"),
        ("Signing in itself is out of scope today (Phase 05)", "Signing in itself is out of scope today (Phase 06)"),
    ],
}
n = 0
for path, pairs in EDITS.items():
    s = path.read_text(encoding="utf-8")
    for old, new in pairs:
        c = s.count(old)
        assert c == 1, f"{path.name}: expected 1 of {old!r}, found {c}"
        s = s.replace(old, new)
        n += 1
    path.write_text(s, encoding="utf-8")
print(f"{n} replacements in {len(EDITS)} files")
