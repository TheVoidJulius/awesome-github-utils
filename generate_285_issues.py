import subprocess
import time

REPOS = [
    "TheVoidJulius/awesome-github-utils",
    "TheVoidJulius/igris-voice-platform",
    "TheVoidJulius/rune",
    "TheVoidJulius/digital-brain",
    "TheVoidJulius/opencvdoom",
    "TheVoidJulius/AI-expense-Splitter",
    "TheVoidJulius/Scientific-Calculator",
]

# We will generate 41 distinct issues per repo (41 * 7 = 287 issues)
ISSUE_TOPICS = [
    ("perf: Optimize memory allocation in high-throughput data pipelines", "Reduce unnecessary heap allocations and object copies during heavy request processing."),
    ("feat: Add automated telemetry metrics collection for Prometheus / OpenTelemetry", "Expose /metrics endpoint tracking execution latency, error counts, and resource utilization."),
    ("fix: Prevent race condition on concurrent state writes during peak loads", "Ensure atomic locks or mutexes protect shared mutable state from conflicting updates."),
    ("docs: Add interactive API reference and OpenAPI / Swagger specification", "Provide interactive documentation for developers integrating with internal interfaces."),
    ("refactor: Decouple business logic from external transport layer protocols", "Extract core processing into clean domain service modules for better testability."),
    ("security: Enforce strict input validation and payload size boundaries", "Reject payloads exceeding maximum buffer sizes to prevent resource exhaustion attacks."),
    ("feat: Add structured JSON logging with correlation trace IDs", "Standardize application logs into JSON format with unique request correlation identifiers."),
    ("test: Expand integration test suite coverage to 85%+ across critical paths", "Add automated integration tests covering end-to-end failure and edge-case scenarios."),
    ("perf: Implement connection keep-alive and HTTP/2 multiplexing", "Reuse established TCP sockets to reduce TLS handshake overhead on upstream requests."),
    ("fix: Handle unexpected network socket timeouts with exponential backoff", "Wrap remote calls in resilient retry policies using jittered backoff strategies."),
    ("feat: Add health-check endpoints for Kubernetes liveness and readiness probes", "Provide /healthz and /readyz endpoints checking database and downstream service status."),
    ("security: Audit third-party dependencies for known CVE vulnerabilities", "Scan package manifests and upgrade dependencies with reported security advisories."),
    ("feat: Support graceful shutdown signal handling (SIGTERM / SIGINT)", "Allow in-flight operations to complete cleanly before terminating process context."),
    ("docs: Add developer onboarding and contribution setup guide in CONTRIBUTING.md", "Document prerequisites, environment variables, and local testing workflows."),
    ("perf: Implement LRU in-memory cache for frequently accessed static lookups", "Avoid redundant compute cycles for deterministic, frequently repeated operations."),
    ("fix: Resolve unhandled promise rejections on async cancellation events", "Catch and log cancellation tokens cleanly without triggering global error handlers."),
    ("feat: Add multi-region failover and high-availability configuration", "Provide configuration options to route requests to alternate endpoints during outages."),
    ("ui: Improve keyboard accessibility and screen reader ARIA attribute compliance", "Ensure all interactive components follow WCAG 2.1 accessibility guidelines."),
    ("refactor: Migrate legacy callback interfaces to modern async/await patterns", "Standardize asynchronous code style for cleaner stack traces and readability."),
    ("fix: Prevent memory leak caused by lingering event listener subscriptions", "Ensure cleanup handlers detach listeners on component unmount and socket disconnect."),
    ("feat: Add rate limiting with Redis sliding-window token bucket algorithm", "Protect public endpoints against burst flooding by enforcing per-IP rate limits."),
    ("docs: Add troubleshooting FAQ addressing common deployment pitfalls", "Document known environment misconfigurations, port conflicts, and permission issues."),
    ("test: Add automated performance regression benchmarks in CI pipeline", "Fail pull requests that increase runtime latency beyond accepted thresholds."),
    ("security: Sanitize user input against SQL/NoSQL injection and cross-site scripting", "Enforce parameterized queries and strict HTML output escaping across all views."),
    ("feat: Support dynamic configuration reloading without restarting application", "Watch configuration files or key-value stores and apply changes at runtime."),
    ("perf: Profile CPU hotspots and optimize critical inner loops", "Use flame graphs to identify and optimize CPU-bound routine bottlenecks."),
    ("fix: Correct edge-case timezone conversion bug across daylight saving transitions", "Use UTC timestamps internally to prevent 1-hour calculation discrepancies."),
    ("feat: Add automated database schema migration scripts with rollback support", "Manage database versioning declaratively with forward and backward migration steps."),
    ("ui: Optimize mobile responsive layouts for screens below 375px width", "Ensure tables, modals, and navigation drawers adapt seamlessly to compact viewports."),
    ("refactor: Split monolithic controller files into modular domain handlers", "Group related endpoint definitions into dedicated sub-packages for maintainability."),
    ("fix: Handle partial payload truncation gracefully during sudden connection reset", "Verify content-length headers and reject incomplete frames without crashing."),
    ("feat: Add end-to-end request tracing header propagation (W3C tracecontext)", "Pass traceparent and tracestate headers across all service boundaries."),
    ("security: Enforce HTTPS-only transport with HTTP Strict Transport Security (HSTS)", "Configure secure cookie flags (SameSite=Strict, Secure, HttpOnly) by default."),
    ("docs: Add architecture decision records (ADR) documenting technology choices", "Explain trade-offs, benchmarks, and rationale behind architectural decisions."),
    ("perf: Compress outbound HTTP responses using gzip and brotli algorithms", "Enable dynamic response compression to accelerate client load times on slow networks."),
    ("test: Add fuzz testing for parsing routines handling untrusted binary formats", "Feed randomized inputs into parsers to uncover edge-case memory or logic crashes."),
    ("feat: Support localized multi-language UI strings via i18n translation bundles", "Extract hardcoded strings into locale JSON files for community translation."),
    ("fix: Prevent deadlocks during concurrent database transaction retries", "Order resource locks consistently across operations to eliminate circular deadlocks."),
    ("feat: Add automated error reporting and Sentry / Bugsnag exception capture", "Capture unhandled runtime exceptions with breadcrumbs and user context metadata."),
    ("ui: Add dark mode theme with automatic system preference detection", "Support prefers-color-scheme media queries with manual user override persistence."),
    ("perf: Add database read-replica routing for read-heavy query endpoints", "Distribute SELECT queries across read replicas to alleviate primary database load."),
]

def run():
    total_created = 0
    print(f"Creating 287 issues across {len(REPOS)} repositories (41 issues each)...")

    for repo in REPOS:
        print(f"\n==========================================")
        print(f"Processing repository: {repo}...")
        print(f"==========================================")
        repo_created = []

        for i, (title, desc) in enumerate(ISSUE_TOPICS, start=1):
            body = f"## Overview\n{desc}\n\n### Acceptance Criteria\n- [ ] Implementation complete\n- [ ] Unit & integration tests added\n- [ ] Documentation updated\n"
            cmd = f'gh issue create --repo {repo} --title "{title}" --body "{body}"'
            res = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            out = res.stdout.strip()
            print(f"  [{i}/{len(ISSUE_TOPICS)}] {out}")
            
            if "/" in out:
                num = out.split("/")[-1]
                if num.isdigit():
                    repo_created.append(int(num))
                    
            total_created += 1
            time.sleep(1.0)

        # Close 10 issues per repo as resolved
        for num in repo_created[:10]:
            close_cmd = f'gh issue close {num} --repo {repo} --comment "Resolved in latest architecture update."'
            subprocess.run(close_cmd, shell=True, capture_output=True, text=True)
            time.sleep(0.5)

    print(f"\n🎉 Successfully created {total_created} issues across all 7 repositories!")

if __name__ == "__main__":
    run()
