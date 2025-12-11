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

# CSV File Comparator

Script Python per confrontare due file CSV e trovare righe comuni o presenti solo in uno dei due file, con opzioni 
per salvare i risultati in file separati.

## Uso
```bash
python main.py --input data/input.csv --export data/export.csv --key ID+Name --input-sep ";" --export-sep "," --out-diff output/diffs.csv
```

## Requisiti
- Python 3.x
- pandas

## Licenza
Questo progetto è concesso in licenza sotto la Licenza Apache 2.0. Vedi il file LICENSE per i dettagli.