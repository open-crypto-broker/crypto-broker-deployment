# Changelog

The list of commits in this changelog is automatically generated in the release process.
The commits follow the Conventional Commit specification.

## [0.6.0] - 2026-12-17

### 🚀 Features

- Pin internal workflows (#110)
- Pin Taskfile versions (#109)
- Add descriptor tests and OpenSSL cross tests (#111)
- Add PQ fixtures and tests for sign-certificate (#105)
- Add Python API tests (#104)
- Setup openbao locally (#98)
- Add multiple different test keys per API (#102)
- Add ML-DSA keys and CA certificate (#101)
- Add sign-verify data fixtures (#96)
- [**breaking**] Create a general settings in Profile file (#92)
- Encrypt decrypt data (#91)
- Support FIPS deployment testing (#86)
- Update profiles regarding nonce strategy and tagLength (#87)
- Support platform stress test execution (#82)
- Add AES-GCM fixtures (#79)
- Add guide for integrating SAP cloud logging (#73)
- Add dependabot config (#70)
- Adjust cli-js client to use bundle (#59)
- Add workflow lint (#64)
- Use hash tagged actions, fix lint issues (#63)
- Add metrics to Grafana (#54)
- Added documentation regarding ingestion of traces & logs to dyn… (#49)
- Adjust test task and include benchmark test (#47)
- Add health test for all client CLIs to Taskfile (#46)
- Add Go CLI to k8s deployment (#40)

### 🐛 Bug Fixes

- Remove encryption tests from test-catalog (#83)
- Adjust end-to-end tests after API renaming (#81)
- Limit create-github-app-token permissions (#76)
- Adjust grep commands for tests (#69)
- Adjust workflow permissions (#67)
- Refactor workflow lint action (#65)
- Adjust parsing of CLI Go response (#62)
- Adjust Grafana metrics dashboard and README (#61)
- Update actions to latest versions for Node 24 support (#60)
- Add env files during CI execution (#58)
- Profile argument moved (#57)
- Run task integration tests only at night (#56)
- Remove GitHub token for GitHub npm access (#52)
- Increase disk quota for JS CF deployment (#42)

### 💼 Other

- Add dotenv files and adjust Cloud Foundry deployment (#55)
- Add otel-collector sidecar to Cloud Foundry deployment (#53)
- Add Jaeger and Grafana LGTM docker compose files (#50)

### 🚜 Refactor

- Split Taskfiles and adjust deployments (#99)
- Split Taskfile into build, testing, deployment tasks (#94)
- Kubernetes deployment updated (#90)
- Adjust workflow files (#72)
- Adjust profile names (#66)
- Adjust output from Crypto Broker server (#48)
- Adjust Docker image tags for Helm deployment (#45)
- Adjust compatibility matrix generation (#44)
- Adjust Task setup (#43)

### 🧪 Testing

- Cover SHAKE output sizes in hash-data checks (#108)

## [0.1.0] - 2025-12-02

### 🚀 Features

- Adjust workflow files and remove local config files (#38)
- Added docker compose test deployment (#26)
- Add git cliff for changelog generation (#23)
- Add delay loop for Cloud Foundry deployment (#20)
- Add release-please workflow (#16)
- New CSR with multiple OU entries (#15)
- Add multiple clients to Cloud Foundry manifest file (#14)
- Adding grep support for macos in taskfile (#12)
- Test custom subject API from clients (#11)
- Add OS and ARCH support for all public task commands (#9)
- A branch can be specified when building clients, server, deploying or testing (#5)
- Run nightly taskfile pipeline (#3)
- Initial-commit

### 🐛 Bug Fixes

- Add branch and tag for git push in workflow (#34)
- Change GitHub workflow token (#21)
- Update CSR files for Cloud Foundry deployment (#18)
- [**breaking**] Adjust certificate output after clients changed to PEM encoding (#6)
- Adjust deployment to Cloud Foundry (#2)

### 💼 Other

- Adjustment of files for the new cli-based structure (#39)

### 🚜 Refactor

- Adjust GitHub ref name in release changelog (#37)
- Adjust flags in dockerfiles (#36)
- Add new profiles, new certificates, and csrs, adjust tests (#35)
- Restructured docker compose files, updated values for Helm (#28)
- Adjust git push command (#33)
- Change environment name (#32)
- Add environment to workflow file (#31)
- Use GitHub App for release workflow (#30)
- Adjust git cliff workflow (#29)
- Remove release-please workflow (#27)
- Adjust taskfile and Cloud Foundry deployment to new CLI flags (#24)

### ⚙️ Miscellaneous Tasks

- Delete CHANGELOG and tag (#41)
