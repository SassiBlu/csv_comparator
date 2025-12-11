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

# csv_comparator/comparator.py
import pandas as pd

class Comparator:
    def __init__(self, input_df: pd.DataFrame, export_df: pd.DataFrame, key_columns: list):
        self.input_df = input_df.copy()
        self.export_df = export_df.copy()
        self.key_columns = key_columns
        self._prepare_dataframes()

    def _prepare_dataframes(self):
        """Pulizia chiavi e rimozione righe incomplete"""
        for df in [self.input_df, self.export_df]:
            for k in self.key_columns:
                df[k] = df[k].astype(str).str.strip().replace('nan', '').replace('NaN', '')
        self.input_df.dropna(subset=self.key_columns, inplace=True)
        self.export_df.dropna(subset=self.key_columns, inplace=True)

    def _get_common_columns(self):
        """Colonne comuni escluse le chiavi"""
        return [c for c in self.input_df.columns if c in self.export_df.columns and c not in self.key_columns]

    def compare(self):
        """Esegue il confronto e ritorna differenze e righe mancanti"""
        common_cols = self._get_common_columns()
        input_sub = self.input_df.set_index(self.key_columns)[common_cols].fillna("").astype(str).apply(lambda x: x.str.strip())
        export_sub = self.export_df.set_index(self.key_columns)[common_cols].fillna("").astype(str).apply(lambda x: x.str.strip())

        keys_input = set(input_sub.index)
        keys_export = set(export_sub.index)
        common_keys = sorted(keys_input & keys_export)
        missing_in_export = sorted(keys_input - keys_export)
        missing_in_input = sorted(keys_export - keys_input)

        diffs = []
        for k in common_keys:
            row_in = input_sub.loc[k]
            row_ex = export_sub.loc[k]
            for col in common_cols:
                v_in = row_in[col]
                v_ex = row_ex[col]
                if v_in != v_ex:
                    diffs.append({
                        "key": k,
                        "column": col,
                        "value_input": v_in,
                        "value_export": v_ex
                    })
        diffs_df = pd.DataFrame(diffs)
        return diffs_df, missing_in_export, missing_in_input
