import argparse
import json
import logging
import time
import yaml
import pandas as pd
import numpy as np
import sys


def setup_logging(log_file):
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )


def load_config(config_path):
    try:
        with open(config_path, "r") as f:
            config = yaml.safe_load(f)

        required_fields = ["seed", "window", "version"]

        for field in required_fields:
            if field not in config:
                raise ValueError(
                    f"Missing required config field: {field}"
                )

        return config

    except Exception as e:
        raise ValueError(f"Invalid config: {str(e)}")


def load_dataset(input_path):
    try:
        df = pd.read_csv(input_path, sep=",")

        if df.empty:
            raise ValueError("Dataset is empty")

        if "close" not in df.columns:
            raise ValueError("Missing required column: close")

        return df

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Input file not found: {input_path}"
        )

    except pd.errors.EmptyDataError:
        raise ValueError("CSV file is empty")

    except pd.errors.ParserError:
        raise ValueError("Invalid CSV format")


def write_metrics(output_path, metrics):
    with open(output_path, "w") as f:
        json.dump(metrics, f, indent=4)


def parse_args():
    parser = argparse.ArgumentParser(
        description="MLOps Technical Assessment"
    )

    parser.add_argument(
        "--input",
        required=True,
        help="Input CSV file"
    )

    parser.add_argument(
        "--config",
        required=True,
        help="Config YAML file"
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Metrics JSON output"
    )

    parser.add_argument(
        "--log-file",
        required=True,
        help="Log file path"
    )

    return parser.parse_args()


def main():
    args = parse_args()

    setup_logging(args.log_file)

    start_time = time.time()

    version = "v1"

    try:
        logging.info("Job started")

        # Load config
        config = load_config(args.config)

        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)

        logging.info(
            f"Config validated | seed={seed}, "
            f"window={window}, version={version}"
        )

        # Load data
        df = load_dataset(args.input)

        logging.info(
            f"Rows loaded: {len(df)}"
        )

        # Rolling mean
        logging.info(
            "Computing rolling mean"
        )

        df["rolling_mean"] = (
            df["close"]
            .rolling(window=window)
            .mean()
        )

        # Signal generation
        logging.info(
            "Generating signals"
        )

        df["signal"] = (
            df["close"] > df["rolling_mean"]
        ).astype(int)

        # Metrics
        rows_processed = len(df)

        signal_rate = float(
            df["signal"].mean()
        )

        latency_ms = int(
            (time.time() - start_time) * 1000
        )

        metrics = {
            "version": version,
            "rows_processed": rows_processed,
            "metric": "signal_rate",
            "value": round(signal_rate, 4),
            "latency_ms": latency_ms,
            "seed": seed,
            "status": "success"
        }

        write_metrics(
            args.output,
            metrics
        )

        logging.info(
            f"Metrics: {metrics}"
        )

        logging.info(
            "Job completed successfully"
        )

        print(
            json.dumps(
                metrics,
                indent=4
            )
        )

        sys.exit(0)

    except Exception as e:

        logging.exception(
            "Job failed"
        )

        error_metrics = {
            "version": version,
            "status": "error",
            "error_message": str(e)
        }

        try:
            write_metrics(
                args.output,
                error_metrics
            )
        except Exception:
            pass

        print(
            json.dumps(
                error_metrics,
                indent=4
            )
        )

        sys.exit(1)


if __name__ == "__main__":
    main()

