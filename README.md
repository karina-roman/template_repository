<!--
Before publishing
1. Replace all {{...}} fields. Use project-name for the repository and project_name for Python imports.
2. Keep the sections, badges and commands that match your project. Optional sections are inside HTML comments. Remove their opening and closing comment lines to show them, or delete the entire block.
3. Check every link and run the quick start from a clean clone. Then remove this note.
-->

<h1 align="center">{{Project title}}</h1>

<p align="center">
  {{In one sentence, say what the project does, for whom, and what it produces.}}
</p>

<!-- OPTIONAL DEMO
<p align="center">
  <a href="{{demo_url}}">
    <img src="https://img.shields.io/badge/🚀_Launch_the_App-0078D4?style=for-the-badge"
         alt="Launch the app" height="32">
  </a>
</p>

<p align="center">
  <sub>{{Describe one thing visitors can try with the demo.}}</sub>
</p>
-->

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/uv-261230?style=flat-square&logo=uv&logoColor=white" alt="uv">
  <img src="https://img.shields.io/badge/Ruff-D7FF64?style=flat-square&logo=ruff&logoColor=black" alt="Ruff">
  <img src="https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white" alt="pytest">
  <img src="https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" alt="GitHub Actions">
</p>

<hr>

{{Describe the problem and why it matters. Explain how the project turns its inputs into a result that someone can use.}}

**Key finding** - {{Give one concrete result with its unit, comparison point and evaluation context. For a tool, describe one example input and its output.}}

**Scope** - {{Explain where the result applies and identify the main limitation.}}

## Quick start

Install [Git](https://git-scm.com/) and [uv](https://docs.astral.sh/uv/getting-started/installation/). The project specifies its Python version in [`.python-version`](.python-version).

```bash
git clone https://github.com/{{github_owner}}/{{repository_name}}.git
cd {{repository_name}}
uv sync --locked
```

Run the remaining commands from the repository root.

<!-- OPTIONAL ENVIRONMENT
Copy the example file and fill in the required values locally. Keep credentials out of Git.

```bash
cp .env.example .env
```

| Variable | Purpose | Required for |
| --- | --- | --- |
| `{{VARIABLE_NAME}}` | {{What this controls}} | {{Which step uses it}} |
-->

{{State whether the first run uses bundled sample data or requires the download described below.}}

```bash
{{command_to_run_the_smallest_working_example}}
```

**Expected output** - {{Show a short example of the result, the file it creates, or the local URL to open.}}

## What is in the repository?

| Path | Purpose |
| --- | --- |
| [`notebooks/`](notebooks/) | Exploratory analysis and experiments |
| [`src/{{package_name}}/`](src/{{package_name}}/) | Reusable Python code |
| [`configs/config.yaml`](configs/config.yaml) | Input paths and project settings |
| [`data/`](data/) | Raw, intermediate and processed data |
| [`reports/`](reports/) | Figures, tables and reports |
| [`tests/`](tests/) | Automated tests |
| [`pyproject.toml`](pyproject.toml) | Package metadata, dependencies and tool settings |
| [`uv.lock`](uv.lock) | Locked dependency versions |
| [`Makefile`](Makefile) | Shortcuts for recurring tasks |
| [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | Automated checks on GitHub |

## Data

The project uses [{{dataset_name}}]({{source_url}}), published by {{provider}}. Each {{row_or_document}} represents {{unit_of_observation}}. The data covers {{period_and_population}}.

1. {{Explain how to obtain the exact release, including any access requirements.}}
2. Save the original file as `data/raw/{{input_filename}}`.
3. {{Describe any preparation step and where it writes the processed data.}}

**Data access and reuse** - {{Identify files included in Git, files users must obtain separately, and any restrictions on redistribution.}}

## Reproduce the results

{{Explain the main method and why it fits the question. Identify any assumptions that affect interpretation.}}

| Step | Command or notebook | Output |
| --- | --- | --- |
| Prepare the inputs | `{{preparation_command}}` | `data/processed/{{processed_filename}}` |
| Run the analysis | `{{analysis_command}}` | {{Main output}} |
| Generate the report | `{{report_command}}` | `reports/{{report_filename}}` |

### Configuration

The following settings come from [`configs/config.yaml`](configs/config.yaml).

| Setting | Default | Effect |
| --- | --- | --- |
| `{{setting_name}}` | `{{default_value}}` | {{Explain what changes when this value changes.}} |

<!-- OPTIONAL MODEL TRAINING
### Train and evaluate a model

```bash
uv run python -m {{package_name}}.train
```

{{Describe the target, baseline, data split, preprocessing and model selection. Explain how the final evaluation data was kept separate.}}

**Saved model** - {{Give the artifact path or registry version. Explain how to select the model used for inference and whether training changes the deployed version.}}
-->

<!-- OPTIONAL RETRIEVAL
### Build and evaluate the search index

```bash
{{index_build_command}}
{{evaluation_command}}
```

{{Identify the document collection, chunking settings, embedding model and index location. Explain when to rebuild the index and how retrieval quality and answer quality are evaluated separately.}}
-->

## Results and limitations

{{Describe the evaluation data or comparison period and how to interpret the figures below.}}

| Measure | Reference | Project result | Interpretation |
| --- | ---: | ---: | --- |
| {{metric_and_unit}} | {{reference_value}} | {{observed_value}} | {{What the difference means}} |

{{Describe one case where the method performs poorly or the data is incomplete. Explain how this affects the conclusions.}}

<!-- OPTIONAL APPLICATION
## Run the application locally

```bash
uv run uvicorn {{package_name}}.app:app --reload
```

- [Interactive application](http://127.0.0.1:8000/{{demo_path}})
- [API documentation](http://127.0.0.1:8000/docs)

{{Describe the required artifacts or external services and provide a sample request with its expected response.}}
-->

## Tests and code quality

```bash
uv run ruff check .
uv run ruff format --check .
uv run pytest -q
```

{{Describe what the tests cover and whether they require data, credentials or a running service.}}

The [GitHub Actions workflow](.github/workflows/ci.yml) runs {{checks}} on {{events_and_branches}}.

<!-- OPTIONAL DOCKER
## Docker and deployment

```bash
docker build -t {{image_name}}:local .
docker run --rm -p {{host_port}}:{{container_port}} {{image_name}}:local
```

{{Explain which artifacts the image includes and which need to be mounted or downloaded. Identify the publishing trigger, registry and image tag. State what triggers deployment and how to verify the running version.}}
-->

<!-- OPTIONAL DOCUMENTATION
## Further reading

- [Dataset documentation](data/README.md)
- [Notebook guide](notebooks/README.md)
- [Package documentation](src/{{package_name}}/README.md)

-->

## License

The source code is available under the [{{license_name}} license](LICENCE). {{Describe any separate terms for data, models or other assets.}}

Copyright © {{year}} [{{author_or_organization}}]({{author_url}})
