<!--
When adapting this file, replace project_name with the Python import name,
fill in the {{...}} fields, and remove any unused rows and this comment.
The relative links assume this file lives in src/project_name/.
-->

# `project_name` Python package

[Project overview and installation](../../README.md) · [Configuration](../../configs/config.yaml) · [Tests](../../tests/)

{{Describe what the package does, the input it accepts and the output it produces.}}

## Where to find the code

| Path | Responsibility |
| --- | --- |
| [`__init__.py`](__init__.py) | Package initialization and any functions exposed directly through `project_name` |
| [`config.py`](config.py) | Resolve project paths and load configuration |
| [`data/`](data/) | Read, validate and clean input data |
| [`features/`](features/) | Transform cleaned inputs into features |
| [`models/`](models/) | Train, evaluate and run models |

## Use the package

Follow the [installation instructions](../../README.md#quick-start) first. Run the following command from the repository root to check which copy of the package Python imports.

```bash
uv run python -c "import project_name; print(project_name.__file__)"
```

For an editable installation, the printed path should end in `src/project_name/__init__.py`.

### Load the configuration

<!-- Keep this example if config.py provides load_config() and the YAML file has a data.raw key. -->

```python
from project_name.config import ROOT_DIR, load_config

config = load_config()
raw_dir = ROOT_DIR / config["data"]["raw"]
print(raw_dir)
```

By default, `load_config()` reads [`configs/config.yaml`](../../configs/config.yaml). Resolving the data path against `ROOT_DIR` lets scripts and notebooks find the same files even when their working directories differ.

### {{Main task, such as preparing a dataset}}

<!-- Replace the example below with a working call to your package. Use a small input and show the expected output. -->

```python
from project_name.{{module}} import {{function_name}}

result = {{function_name}}({{sample_input}})
print(result)
```

**Expected output** - {{Show the returned value or the path and contents of the generated file.}}

## How the code works

{{Name the entry point a developer should open first. Explain which steps run in order and which can be called independently.}}

| Step | Function | Input | Output |
| --- | --- | --- | --- |
| Load | `{{module.function}}` | {{File format or source}} | {{Object type and required fields}} |
| Transform | `{{module.function}}` | {{Required fields or shape}} | {{Transformed data and key changes}} |
| Produce results | `{{module.function}}` | {{Prepared inputs}} | {{Return value or saved artifact}} |

**Assumptions and error handling** - {{Explain how the package handles missing values, invalid inputs or unavailable resources. Give one example a caller should handle.}}

<!-- OPTIONAL MODEL INFERENCE
### Training and inference

Describe which transformations are fitted during training, where the fitted artifacts are stored, and how inference loads them. Document the expected feature names, order, types and prediction format.
-->

<!-- OPTIONAL RETRIEVAL
### Indexing and retrieval

Describe how documents are split and indexed, which embedding model is used, and when the index needs rebuilding. Include a sample query and the fields returned for each match.
-->

## Test changes

Run these commands from the repository root.

```bash
uv run pytest -q
uv run ruff check src/project_name tests
uv run ruff format --check src/project_name tests
```

{{Link to the relevant test files and explain which fixtures or external resources they require.}}
