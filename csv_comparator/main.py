# Copyright 2025 Ivan Gjoni
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# csv_comparator/main.py
import argparse
from pathlib import Path
from csv_comparator.reader import read_csv
from csv_comparator.normalizer import normalize_values
from csv_comparator.comparator import Comparator

def main(args):
    input_df = normalize_values(read_csv(args.input, sep=args.input_sep))
    export_df = normalize_values(read_csv(args.export, sep=args.export_sep))
    key_columns = [k.strip() for k in args.key.split("+")]

    comparator = Comparator(input_df, export_df, key_columns)
    diffs_df, missing_in_export, missing_in_input = comparator.compare()

    out_diff = Path(args.out_diff)
    out_diff.parent.mkdir(parents=True, exist_ok=True)
    diffs_df.to_csv(out_diff, index=False)

    print(f"Differenze salvate in {out_diff}")
    print(f"Righe mancanti in export: {len(missing_in_export)}")
    print(f"Righe mancanti in input: {len(missing_in_input)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Confronto generico CSV con chiave primaria composta")
    parser.add_argument("--input", required=True, help="CSV di input")
    parser.add_argument("--export", required=True, help="CSV di export")
    parser.add_argument("--key", required=True, help="Chiave primaria o composta, es. 'ID' o 'ID+Name'")
    parser.add_argument("--input-sep", default=";", help="Separatore CSV input")
    parser.add_argument("--export-sep", default=",", help="Separatore CSV export")
    parser.add_argument("--out-diff", default="diffs.csv", help="CSV con differenze")
    args = parser.parse_args()
    main(args)
