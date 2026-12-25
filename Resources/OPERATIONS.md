# Operating SYSTEM SHIELD

## Enable and verify

1. Install both workflows, the catalog, scripts and documentation together on the default branch main. In Settings → Actions → General, allow GitHub Actions and actions/checkout. The publication job requests contents write via the temporary GitHub token. No personal token, paid API or laptop process is needed.
2. Check repository and organization rules. Direct updates must be permitted for the workflow identity. Keep required reviews and signing rules intact. If these block direct commits, pause this publisher pending an approved change to the delivery process.
3. Open Actions → Daily learning → Run workflow, select main and run once. This publishes real due lessons. Before 09:00 IST or after all slots are complete it only reports status. For validation alone run Validate learning library.
4. Inspect the job summary, main history and [dashboard](../PROGRESS.md). A skipped job may mean the pause variable is set or a different branch was selected.

## Cadence and recovery

| IST daily | UTC daily | Assignment |
| --- | --- | --- |
| 09:00 | 03:30 | Foundations |
| 12:00 | 06:30 | Web defense |
| 15:00 | 09:30 | Remediation |
| 18:00 | 12:30 | Interview or exercise |
| 21:00 | 15:30 | Reference guide |
| 22:30 | 17:00 | Same-day reconciliation |

Every run reconciles all due slots against main. A shared concurrency group serializes writers. The publisher counts GitHub Actions bot commits by committer time in Asia/Kolkata and identifies completed slots by Learning-Slot trailers. Other commits by that bot consume capacity too. The author uses Makarand Jadhav's GitHub ID and login under the [GitHub noreply convention](https://docs.github.com/en/account-and-profile/reference/email-addresses-reference). The committer is github-actions[bot]. Recheck identity after a rename.

The runner fetches the current branch before each attempt. An ordinary push rejects competing changes. On failure the runner waits five then ten seconds and checks main again. Already accepted commits count even if the connection dropped. Jobs stop at the date boundary and avoid new commits in the final minute. Missed days are never backdated. [GitHub scheduling](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) can be delayed or dropped. Check for inactivity suspension on public repositories.

## Pause or disable

Set the repository Actions variable LEARNING_PAUSED to true under Settings → Secrets and variables → Actions → Variables. Delete it or set false to resume. Cancel any already running publisher separately. To disable scheduling and manual publication entirely, use Actions → Daily learning → overflow menu → Disable workflow. Re-enable there to restore it.

## Troubleshooting

- **Empty track** — Follow [contribution instructions](../CONTRIBUTING.md) to add reviewed lessons. A warning leaves that slot unused. Run again before midnight to catch up. The initial 25 entries cover five complete sets. A full year at capacity requires 1,825 entries.
- **Invalid content** — Run the validator locally. Check duplicated titles, similar text, broken relative paths, missing sections and README markers. Keep the reviewed catalog append-only. Restore accidentally removed lessons from history before resuming.
- **Rejected push** — Review Actions logs for token permissions, branch rules or concurrent changes. Correct the cause and dispatch again on main. Never force push.
- **Test failure** — Run the three commands in CONTRIBUTING.md. Tests create disposable file-only Git remotes and never contact GitHub. Production scripts use the Python standard library and the runner's timezone database.
- **Missed schedule** — Check Actions status, usage limits, pause state and default branch. Enable GitHub failure notifications. Manual runs use the current IST date and cannot prefill future slots.

The preserved daily-log is historical. The previous daily.yml path now hosts read-only validation.
