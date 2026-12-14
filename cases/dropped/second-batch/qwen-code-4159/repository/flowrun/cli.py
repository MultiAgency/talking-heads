import argparse

from flowrun.engine import Engine

SANDBOX_MARKER = "FLOWRUN_SANDBOX"


def build_parser():
    parser = argparse.ArgumentParser(prog="flowrun")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("run")
    finish = sub.add_parser("finish")
    finish.add_argument("run_id", type=int)
    sub.add_parser("list")
    return parser


def parse_args(argv=None):
    return build_parser().parse_args(argv)


def main(argv=None, engine=None):
    args = parse_args(argv)
    engine = engine or Engine()
    if args.command == "run":
        return engine.start_run()
    if args.command == "finish":
        return engine.finish_run(args.run_id)
    return engine.list_runs()
