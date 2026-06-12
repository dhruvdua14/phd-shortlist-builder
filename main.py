import argparse
import sys
import json
from pipeline import ShortlistPipeline


def main():
    parser = argparse.ArgumentParser(description="Ambitio CLI Shortlist Generation Engine")
    parser.add_argument("--profile", required=True, help="Path to input student JSON file")
    parser.add_argument("--output", required=True, help="Path to write output shortlist JSON")

    args = parser.parse_args()
    pipeline = ShortlistPipeline()

    try:
        with open(args.profile, "r") as f:
            profile_data = json.load(f)
        output_data = pipeline.run_pipeline(profile_data)
        with open(args.output, "w") as f:
            f.write(output_data.model_dump_json(indent=2))
        print(f"Success! Compiled output exported cleanly to: {args.output}")
    except Exception as e:
        print(f"Execution Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()