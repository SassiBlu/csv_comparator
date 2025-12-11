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

# csv_comparator/reader.py
import pandas as pd

def clean_name(s):
    """Pulisce il nome di una colonna rimuovendo spazi e virgolette"""
    if pd.isna(s):
        return ""
    return str(s).strip().strip('"').strip()

def read_csv(path: str, sep: str = ",", header: int = 0) -> pd.DataFrame:
    """Legge un CSV e pulisce i nomi delle colonne"""
    df = pd.read_csv(path, sep=sep, header=header, dtype=str, engine="python")
    df.columns = [clean_name(c) for c in df.columns]
    return df
