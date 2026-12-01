#!/usr/bin/env python3
"""One-off backfill: an appsumo-data checkout -> NCB.

Standard library only. Does not fetch git and does not push.

    python3 pipeline/backfill_from_branch.py --data-dir DIR --dry-run
    python3 pipeline/backfill_from_branch.py --data-dir DIR [--run-id ID]

--data-dir is a checkout of the appsumo-data branch (the same layout ncb_sync reads).
--dry-run plans the upserts and does not open a socket.
A real run writes only when APPSUMO_NCB_WRITE is exactly "true", only to
https://api.nocodebackend.com, using NCB_INSTANCE and NCB_SECRET_KEY from the
environment. The runs row is stored with run_trigger=backfill. Natural keys make
a second run a no-op when the snapshot is unchanged.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ncb_sync  # noqa: E402


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if '--trigger' in args:
        print('backfill_from_branch.py always uses run_trigger=backfill', file=sys.stderr)
        return 2
    return ncb_sync.main(['--trigger', 'backfill', *args])


if __name__ == '__main__':
    sys.exit(main())
