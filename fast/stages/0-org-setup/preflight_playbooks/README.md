# FAST Stage 0 Preflight Playbooks

This directory contains a collection of Ansible playbooks designed to ensure that all requirements for running FAST Stage 0 are met. The playbooks are divided into passive checks and active "fix" helpers.

## Playbooks

### Passive Checks (Information Gathering)

- **`preflight.yml`**: This is the primary entry point. It performs a comprehensive, non-destructive suite of checks including:
  - Presence and versions of required tools (`gcloud`, `terraform`).
  - Authentication status for both the `gcloud` CLI and Application Default Credentials (ADC).
  - Existence of required Cloud Identity groups.
  - Organization-level IAM permissions for the current user and the admin group.
  - Quota project configuration and status.

### Fix Playbooks (Active Configuration)

These playbooks perform changes in your environment or GCP organization to resolve issues identified by the preflight check:

- **`login.yml`**: An interactive helper that checks authentication status and provides the exact commands needed to log in to the `gcloud` CLI and update ADC if they are missing or expired.
- **`setup_quota_project.yml`**: Detects or creates a dedicated project to be used for API quota tracking, enables the necessary services, and configures your local ADC to use it.
- **`setup_groups.yml`**: Verifies the existence of the required Cloud Identity groups (Admins, Security, Networking, etc.) and attempts to create any that are missing. It also ensures the current user is a member of the organization admins group.
- **`bootstrap_permissions.yml`**: Grants the initial set of organization-level IAM roles required for the bootstrap process to the organization admins group.

## Installation

To run these playbooks, you need to have Ansible installed. The recommended way to install Ansible and its dependencies is to use a Python virtual environment.

1. **Create a virtual environment:**
   ```bash
   python3 -m venv .venv
   ```

2. **Activate the virtual environment:**
   ```bash
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Once the virtual environment is activated, you can run the playbooks using `ansible-playbook`. By default, the playbooks look for your configuration in `../0-org-setup.auto.tfvars`.

```bash
ansible-playbook preflight.yml
```

If your configuration file is in a different location, you can override it using the `tfvars_file` variable:

```bash
ansible-playbook preflight.yml -e "tfvars_file=/path/to/your.tfvars"
```

## Example Report

When running the `preflight.yml` playbook, you will see a summary report like the following:

```text
======================================================================
                      PREFLIGHT CHECK RESULTS
======================================================================

[ SYSTEM ]
[PASS] gcloud installed          : /usr/bin/gcloud (Google Cloud SDK 551.0.0)
[PASS] terraform installed       : /usr/bin/terraform (v1.14.3)

[ AUTHENTICATION ]
[FAIL] gcloud CLI session        : Session expired or not logged in. Recommendation: run login.yml

[ REMAINING CHECKS ]
[SKIP] All other checks          : Skipped due to gcloud authentication failure
======================================================================
```

### Successful Report

A fully successful preflight check will look like this:

```text
======================================================================
                      PREFLIGHT CHECK RESULTS
======================================================================

[ SYSTEM ]
[PASS] gcloud installed          : /usr/bin/gcloud (Google Cloud SDK 551.0.0)
[PASS] terraform installed       : /usr/bin/terraform (v1.14.3)

[ AUTHENTICATION ]
[PASS] gcloud CLI session        : Authenticated as admin-user@example.com

[ GOOGLE AUTH ]
[PASS] ADC token issuance        : User: admin-user@example.com
[PASS] OAuth scopes              : ... https://www.googleapis.com/auth/cloud-platform ...
[PASS] ADC quota project         : Quota project: adc-quota-1234
[PASS] Quota project APIs        : All required APIs enabled
[PASS] Quota project Billing     : Billing Enabled

[ GOOGLE IAM ]
[PASS] Project creation perm     : Permission granted
[PASS] Cloud Identity groups     : All groups exist
[PASS] Admin membership          : User is in group:gcp-organization-admins@example.com
[PASS] Billing account perm      : Permissions granted
[PASS] Org IAM modification      : Permission granted
[PASS] Bootstrap Roles           : All roles granted
======================================================================
```