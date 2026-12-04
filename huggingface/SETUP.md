# Sync Fair Trade UX Design System to Hugging Face

This is a one-way export from the reviewed [GitHub repository](https://github.com/Double-FW/Fair_Trade_UX_design_system) to the existing [Hugging Face dataset](https://huggingface.co/datasets/GarethFW/Fair_Trade_UX_design_system). Only the 50 root Markdown files in the approved allowlist are exported. Linked pages, nested evaluation cases and scripts are not fetched or exported. New files must be reviewed and added to the allowlist before they appear in the dataset.

The first publication replaces an absent, empty or exact MIT starter dataset card. If other managed files or a different card already exist without matching provenance, the job stops before writing. The publisher leaves unrelated destination files and dataset visibility intact. The dataset visibility determines who can read the exported guidance.

## 1. Set up a Hugging Face token

1. Open [Hugging Face access tokens](https://huggingface.co/settings/tokens) while signed in as `GarethFW`.
2. Select **Create new token**, choose **Fine-grained** and name it `fair-trade-github-sync`.
3. Restrict it to the dataset `GarethFW/Fair_Trade_UX_design_system` and grant read access to repository contents and write access to repository contents/settings. Create and copy the token.

**Expected outcome:** The token can read and write this dataset. Do not put the token in a file, commit, issue, log or chat.

## 2. Add the GitHub secret and variable

1. Open [GitHub Actions secrets](https://github.com/Double-FW/Fair_Trade_UX_design_system/settings/secrets/actions). Select **New repository secret**, set **Name** to `HF_TOKEN`, paste the token as **Secret**, and select **Add secret**.
2. Open [GitHub Actions variables](https://github.com/Double-FW/Fair_Trade_UX_design_system/settings/variables/actions). Select **New repository variable**. Set **Name** to `HF_DATASET_ID` and **Value** to `GarethFW/Fair_Trade_UX_design_system`, then save it.

**Expected outcome:** GitHub lists the secret name and the exact dataset variable. The secret value remains hidden.

## 3. Merge the sync pull request

Open the [sync pull requests](https://github.com/Double-FW/Fair_Trade_UX_design_system/pulls?q=is%3Apr+head%3Ahuggingface-fair-trade-sync), review the changes, then select **Merge pull request** and **Confirm merge**.

| File | Purpose |
|---|---|
| [`.github/workflows/huggingface-sync.yml`](../.github/workflows/huggingface-sync.yml) | Runs the checks, export and weekly publication. |
| [`huggingface/export-config.json`](export-config.json) | Approves the source documents and fixes the destination. |
| [`huggingface/requirements.txt`](requirements.txt) | Declares the publishing library. |
| [`huggingface/SETUP.md`](SETUP.md) | These instructions. |
| [`scripts/sync_huggingface.py`](../scripts/sync_huggingface.py) | Builds and publishes the dataset. |
| [`tests/test_sync_huggingface.py`](../tests/test_sync_huggingface.py) | Tests chunking and publishing safeguards. |

**Expected outcome:** All six files are on `main`. Merging this pull request does not automatically publish: the first sync is manual or scheduled.

## 4. Run the first sync

1. Open [Sync Fair Trade UX Design System dataset](https://github.com/Double-FW/Fair_Trade_UX_design_system/actions/workflows/huggingface-sync.yml).
2. Select **Run workflow**, choose **main**, then select the green **Run workflow** button. Refresh to see the run.
3. Open the run and the **publish** job. Check the test, build and publish steps.

**Expected outcome:** The run is green. The build log gives a GitHub source SHA and document and section counts. The publish step reports an update, or says the dataset is already up to date.

## 5. Verify the dataset and weekly run

1. Open [Hugging Face Files and versions](https://huggingface.co/datasets/GarethFW/Fair_Trade_UX_design_system/tree/main). Check `README.md`, `LICENSE`, `documents.jsonl`, `knowledge_chunks.jsonl`, `provenance.json`, `record_schema.json` and `export_manifest.json`.
2. Open `provenance.json` and compare `source_commit` with the SHA in the GitHub build log. The [dataset card](https://huggingface.co/datasets/GarethFW/Fair_Trade_UX_design_system) describes the `documents` and `knowledge_chunks` configurations. Viewer processing can take time.
3. Optionally repeat the manual run on the same GitHub commit. It should report **No changes; the dataset is already up to date**.
4. Check the [workflow history](https://github.com/Double-FW/Fair_Trade_UX_design_system/actions/workflows/huggingface-sync.yml) after Monday at **07:23 UTC** (07:23 GMT or 08:23 BST). A green run labelled **Scheduled** confirms the weekly trigger; GitHub can start it later than scheduled.

**Expected outcome:** GitHub remains the authoring source and the approved guidance is refreshed weekly. A successful sync does not update existing downstream model copies automatically.

## If a run fails

- **Workflow is missing:** confirm the pull request was merged, the workflow file is on `main` and GitHub Actions is enabled.
- **Fixed destination mismatch:** check `HF_DATASET_ID` exactly, with no URL prefix or trailing slash.
- **Missing token or HTTP 401/403:** check the `HF_TOKEN` secret, dataset-specific read/write permissions and access to the destination.
- **Existing card, managed files or provenance need review:** no write was made. Inspect the dataset history and current files before deciding how to resolve the collision; do not remove them blindly.
- **Source is not public or licence changed:** publication stops. Review the source visibility or licence before changing the workflow.
- **Destination changed during upload:** inspect its latest commit, then start a fresh manual run.
