#!/usr/bin/env python

import sys, re
from argparse import ArgumentParser

# Define command-line arguments.
parser = ArgumentParser(description = 'Classify a sequence as DNA or RNA')
parser.add_argument("-s", "--seq", type = str, required = True, help = "Input sequence")
parser.add_argument("-m", "--motif", type = str, required = False, help = "Motif")

if len(sys.argv) == 1:
    parser.print_help()
    sys.exit(1)

# Parse arguments and normalize the input sequence.
args = parser.parse_args()
args.seq = args.seq.upper()

# A valid DNA/RNA sequence can only contain A, C, G, T and/or U.
# DNA uses T, RNA uses U. A sequence containing both T and U is invalid.
if re.search('^[ACGTU]+$', args.seq):
    has_t = re.search('T', args.seq)
    has_u = re.search('U', args.seq)

    if has_t and has_u:
        print('The sequence is not DNA nor RNA')
    elif has_t:
        print('The sequence is DNA')
    elif has_u:
        print('The sequence is RNA')
    else:
        print('The sequence can be DNA or RNA')
else:
    print('The sequence is not DNA nor RNA')

# Optional motif search in the normalized sequence.
if args.motif:
    args.motif = args.motif.upper()
    print(f'Motif search enabled: looking for motif "{args.motif}" in sequence "{args.seq}"... ', end = '')
    if re.search(args.motif, args.seq):
        print("FOUND")
    else:
        print("NOT FOUND")
