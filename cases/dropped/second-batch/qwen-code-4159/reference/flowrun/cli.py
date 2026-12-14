import argparse
import os

from flowrun.engine import Engine, Refused

SANDBOX_MARKER = "FLOWRUN_SANDBOX"


def build_parser():
    parser = argparse.ArgumentParser(prog="flowrun")
    sub = parser.add_subparsers(dest="command", required=True)
    run = sub.add_parser("run")
    run.add_argument("--handoff-session", default="")
    run.add_argument("--session-id", default="")
    finish = sub.add_parser("finish")
    finish.add_argument("run_id", type=int)
    finish.add_argument("--parent-session", default="")
    sub.add_parser("list")
    return parser


def parse_args(argv=None):
    return build_parser().parse_args(argv)


def main(argv=None, engine=None):
    args = parse_args(argv)
    engine = engine or Engine()
    if args.command == "run":
        if args.handoff_session:
            if not os.environ.get(SANDBOX_MARKER):
                raise Refused("handoff flags need the sandbox marker")
            return engine.start_run(args.handoff_session)
        if args.session_id:
            if any(
                r.session_id == args.session_id and r.status == "running"
                for r in engine.list_runs()
            ):
                raise Refused("session id already in use")
            return engine.start_run(args.session_id)
        return engine.start_run()
    if args.command == "finish":
        if args.parent_session and not os.environ.get(SANDBOX_MARKER):
            raise Refused("handoff flags need the sandbox marker")
        run = engine.finish_run(args.run_id)
        if args.parent_session:
            run.session_id = args.parent_session
        return run
    return engine.list_runs()
