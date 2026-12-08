# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Changed

- `ExcelParser.serialize()` now runs `validate()` itself if it has not been run
  since the most recent `parse()`, so a vocabulary can no longer be written
  without carrying over the terms of its published version.

### Deprecated

### Removed

### Fixed

### Security

## [0.1.0] - {{YYYY-MM-DD}}

### Added

- Initial release.

[Unreleased]: https://github.com/aus-plant-phenomics-network/appn-linked-data/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/aus-plant-phenomics-network/appn-linked-data/releases/tag/v0.1.0
