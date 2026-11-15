"""argparse front-end, never finished."""
import argparse


def build_parser():
    parser = argparse.ArgumentParser(prog="vault")
    sub = parser.add_subparsers(dest="cmd", required=True)
    put = sub.add_parser("put")
    put.add_argument("key")
    put.add_argument("value")
    get = sub.add_parser("get")
    get.add_argument("key")
    return parser
