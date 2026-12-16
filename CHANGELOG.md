# Changelog

## [1.3.5](https://github.com/felddy/weewx-home-assistant/compare/v1.3.4...v1.3.5) (2026-12-16)


### Miscellaneous Chores

* **ci:** bump reusable workflow refs to v8 ([c21a435](https://github.com/felddy/weewx-home-assistant/commit/c21a435afe57a0d19f2d6d1de1e3623b1196dd32))
* **ci:** bump reusable workflow refs to v8 ([#99](https://github.com/felddy/weewx-home-assistant/issues/99)) ([2d22cba](https://github.com/felddy/weewx-home-assistant/commit/2d22cbae22e39c96c34606de9e9462e0167c8479))

## [1.3.4](https://github.com/felddy/weewx-home-assistant/compare/v1.3.3...v1.3.4) (2026-12-16)


### Bug Fixes

* **deps:** bump filelock past GHSA-8gxc-gmm5-cjc4 and GHSA-cx2x-xp53-fq3w ([e865e26](https://github.com/felddy/weewx-home-assistant/commit/e865e269ec116a7e8a0b4a51806999250cff556d))


### Miscellaneous Chores

* **ci:** bump reusable workflow refs to v7 ([#94](https://github.com/felddy/weewx-home-assistant/issues/94)) ([f60fede](https://github.com/felddy/weewx-home-assistant/commit/f60fede27dae578c19550837fdade53b8848545b))
* **deps-dev:** bump coverage from 7.17.5 to 7.18.0 ([090f6e3](https://github.com/felddy/weewx-home-assistant/commit/090f6e3f260fac8a8a4087a0f4c41b61ee4c7824))
* **deps-dev:** bump coverage from 7.17.5 to 7.18.0 ([#96](https://github.com/felddy/weewx-home-assistant/issues/96)) ([f8d51b4](https://github.com/felddy/weewx-home-assistant/commit/f8d51b4085c43e31a22717f93b71d1fc656cbbd7))
* **deps-dev:** bump semver from 3.1.3 to 3.2.0 ([f50b65f](https://github.com/felddy/weewx-home-assistant/commit/f50b65f8e944afac0332270f82f1f9942cd476bd))
* **deps-dev:** bump semver from 3.1.3 to 3.2.0 ([#95](https://github.com/felddy/weewx-home-assistant/issues/95)) ([8af5403](https://github.com/felddy/weewx-home-assistant/commit/8af540375823cc84435569e519d833827ad6ecd1))
* **deps-dev:** bump semver from 3.2.0 to 3.2.1 ([12a912c](https://github.com/felddy/weewx-home-assistant/commit/12a912ce8c88d627739ddb812b44447755ef1e97))
* **deps:** combine queued dependency updates ([c3410d6](https://github.com/felddy/weewx-home-assistant/commit/c3410d64c50f7872ec15dc9a2d7156ea9250e234))
* **deps:** combine queued dependency updates ([#98](https://github.com/felddy/weewx-home-assistant/issues/98)) ([a057399](https://github.com/felddy/weewx-home-assistant/commit/a05739946db477d4a2fcbba416ed89fb5fd0dd40))
* **lint:** adopt the run-time rendered pre-commit config ([9857472](https://github.com/felddy/weewx-home-assistant/commit/98574726d36daba6f42b31434c4a18c7048b16b9))
* **lint:** adopt the run-time rendered pre-commit config ([#92](https://github.com/felddy/weewx-home-assistant/issues/92)) ([675b0fd](https://github.com/felddy/weewx-home-assistant/commit/675b0fdbc3adc3f34eb9b48a0d07d13ba1de1078))

## [1.3.3](https://github.com/felddy/weewx-home-assistant/compare/v1.3.2...v1.3.3) (2026-12-04)


### Bug Fixes

* **controller:** set the broker host before starting the network thread ([12dff21](https://github.com/felddy/weewx-home-assistant/commit/12dff219ffb1174dbca2f9255f34a2331c73bd82)), closes [#74](https://github.com/felddy/weewx-home-assistant/issues/74)
* **controller:** set the broker host before starting the network thread ([#91](https://github.com/felddy/weewx-home-assistant/issues/91)) ([1ae77ec](https://github.com/felddy/weewx-home-assistant/commit/1ae77ec092fed2f2bbddb3e3885e7eb008705839))


### Miscellaneous Chores

* **deps-dev:** bump coverage from 7.17.4 to 7.17.5 ([5341fe3](https://github.com/felddy/weewx-home-assistant/commit/5341fe32200ab398c0bc5228c8e9453abae14170))
* **deps-dev:** bump coverage from 7.17.4 to 7.17.5 ([#90](https://github.com/felddy/weewx-home-assistant/issues/90)) ([1cdb487](https://github.com/felddy/weewx-home-assistant/commit/1cdb48769ac2e6d2f61648b05356f23cfb9df830))
* **deps-dev:** bump semver from 3.1.2 to 3.1.3 ([664ee95](https://github.com/felddy/weewx-home-assistant/commit/664ee95623ceaef8263c8aeb9029540aa767e8d6))
* **deps-dev:** bump semver from 3.1.2 to 3.1.3 ([#89](https://github.com/felddy/weewx-home-assistant/issues/89)) ([a979c9e](https://github.com/felddy/weewx-home-assistant/commit/a979c9e918d6eb6e77f5cca31c64caea679c3f37))
* **lint:** sync pre-commit config with the central base ([#86](https://github.com/felddy/weewx-home-assistant/issues/86)) ([e28ad10](https://github.com/felddy/weewx-home-assistant/commit/e28ad1006a0eba1cee415d8a8544f6e910753b85))
* **lint:** sync pre-commit config with the central base ([#88](https://github.com/felddy/weewx-home-assistant/issues/88)) ([88c3d2b](https://github.com/felddy/weewx-home-assistant/commit/88c3d2bab889266c2a6da5ccb6c4e57bffd8427c))

## [1.3.2](https://github.com/felddy/weewx-home-assistant/compare/v1.3.1...v1.3.2) (2026-11-21)


### Bug Fixes

* **controller:** connect to MQTT only after controller is fully initialized ([8b48626](https://github.com/felddy/weewx-home-assistant/commit/8b48626ddc8b62669103af7137b0e2a0ec48dcc5))
* **controller:** connect to MQTT only after controller is fully initialized ([#85](https://github.com/felddy/weewx-home-assistant/issues/85)) ([d1282b2](https://github.com/felddy/weewx-home-assistant/commit/d1282b2604ec3804361e238f34aa6ed1d62125a6))
* **label-automerge:** trigger on pull_request instead of pull_request_target ([33f6ed9](https://github.com/felddy/weewx-home-assistant/commit/33f6ed9683295513c22de683cc653a0b9e5885d8))
* **label-automerge:** trigger on pull_request instead of pull_request_target ([#72](https://github.com/felddy/weewx-home-assistant/issues/72)) ([2742635](https://github.com/felddy/weewx-home-assistant/commit/27426357bd38d1d7ed0371b1f540a0cff553a1e6))


### Miscellaneous Chores

* **deps:** bump pydantic, paho-mqtt, coverage, and semver ([#84](https://github.com/felddy/weewx-home-assistant/issues/84)) ([b8e02d8](https://github.com/felddy/weewx-home-assistant/commit/b8e02d83fca497923e1f9b8e655004747d931756))
* **deps:** track reusable-workflows v6 ([193c69b](https://github.com/felddy/weewx-home-assistant/commit/193c69bf7c7a1ea616b117a13fdd8c4979f4e25c))
* **deps:** track reusable-workflows v6 ([#83](https://github.com/felddy/weewx-home-assistant/issues/83)) ([2dc6486](https://github.com/felddy/weewx-home-assistant/commit/2dc6486590086955850c3a896a552c0720ccaab5))
* **lint:** sync pre-commit config with the central base ([#76](https://github.com/felddy/weewx-home-assistant/issues/76)) ([2bf47cb](https://github.com/felddy/weewx-home-assistant/commit/2bf47cbb73ef4eabeae1f17bfc73015c0f1a6e91))

## [1.3.1](https://github.com/felddy/weewx-home-assistant/compare/v1.3.0...v1.3.1) (2026-11-05)


### Bug Fixes

* **dependabot:** point at ecosystems that still exist ([b7fefd3](https://github.com/felddy/weewx-home-assistant/commit/b7fefd3a62c84e642af723f9c5af22f10b58741d))
* **dependabot:** point at ecosystems that still exist ([07e28d6](https://github.com/felddy/weewx-home-assistant/commit/07e28d6bf5fe5b7365be543d9e8e9216460d2e15))


### Miscellaneous Chores

* **lint:** sync pre-commit config with the central base ([971688c](https://github.com/felddy/weewx-home-assistant/commit/971688c985b4542710be115561a637c7f9600f3d))
* **lint:** sync pre-commit config with the central base ([98aec5b](https://github.com/felddy/weewx-home-assistant/commit/98aec5b3d71f383ce8b34d125c649284a15280d8))
* **lint:** sync pre-commit config with the central base ([4d8ce55](https://github.com/felddy/weewx-home-assistant/commit/4d8ce55f57f284485020fc1af61c68617c07c026))
* **lint:** sync pre-commit config with the central base ([b91f3a2](https://github.com/felddy/weewx-home-assistant/commit/b91f3a2f8befe4ba32958e1f01b757e2006e9f33))

## [1.3.0](https://github.com/felddy/weewx-home-assistant/compare/v1.2.1...v1.3.0) (2026-11-01)


### Features

* **build:** adopt the reusable uv-based python-build pipeline ([111db96](https://github.com/felddy/weewx-home-assistant/commit/111db969b4645f00198119d1597e46d5b1c7e8a3))
* **build:** adopt the reusable uv-based python-build pipeline ([2749e40](https://github.com/felddy/weewx-home-assistant/commit/2749e40cbdad5c16fface3912c7985bbd46e2c65))
* **housekeeping:** onboard to the reusable-workflows Phase E set ([122f1c3](https://github.com/felddy/weewx-home-assistant/commit/122f1c305cc1a9320e59a5cff9972bc9cc5a5f94))
* **housekeeping:** onboard to the reusable-workflows Phase E set ([9c169fc](https://github.com/felddy/weewx-home-assistant/commit/9c169fc3223ffec0e1f4752111426c1c9da3d627))


### Bug Fixes

* **rulesets:** the lint context uses the caller job's display name ([03860ac](https://github.com/felddy/weewx-home-assistant/commit/03860aca9a76c10f9cb0fe2b185e1d42045ef643))

## [1.2.1](https://github.com/felddy/weewx-home-assistant/compare/v1.2.0...v1.2.1) (2026-10-24)


### Bug Fixes

* register unit groups for unconverted Vantage observations ([e87edb6](https://github.com/felddy/weewx-home-assistant/commit/e87edb680f7e057bc6b98e45e669ee2e8a985d23))
* register unit groups for unconverted Vantage observations ([ebdeb13](https://github.com/felddy/weewx-home-assistant/commit/ebdeb13198c3ae27faea7bf718080372e531a559))

## [1.2.0](https://github.com/felddy/weewx-home-assistant/compare/v1.1.0...v1.2.0) (2026-10-24)


### Features

* add Python 3.14 and 3.15 support ([8e012c2](https://github.com/felddy/weewx-home-assistant/commit/8e012c28977a5824920667a7cfc789fd9b0f20c8))
* add Python 3.14 and 3.15 support ([7d6366e](https://github.com/felddy/weewx-home-assistant/commit/7d6366e6befd3d37ebcbaf03c881d289adcfc21b))


### Bug Fixes

* recognize windrun and stop warning for unit-less measurements ([e2d7c50](https://github.com/felddy/weewx-home-assistant/commit/e2d7c504f58074dc3fbecf0454a8ff050d237e63))
* recognize windrun and stop warning for unit-less measurements ([a7e9e8a](https://github.com/felddy/weewx-home-assistant/commit/a7e9e8afc20e4f08ffef5cbc9258bd86c1bbaae4))


### Miscellaneous Chores

* manage GitHub rulesets as code ([48e4f42](https://github.com/felddy/weewx-home-assistant/commit/48e4f42e9cf3d61ab69356080f274e6d81c5e10d))
* manage GitHub rulesets as code ([cc39b54](https://github.com/felddy/weewx-home-assistant/commit/cc39b54ab7c9691de977ff0617a538fddacb3ac2))
* render documentation from version templates ([782fcc0](https://github.com/felddy/weewx-home-assistant/commit/782fcc041e3a62719ca9831a5a13edc95356f8e2))
* render documentation from version templates ([8d055a0](https://github.com/felddy/weewx-home-assistant/commit/8d055a05f7748f384c114f9ca4612b7f95ee55db))
* satisfy yamllint line length in render workflow ([4134831](https://github.com/felddy/weewx-home-assistant/commit/41348313c9c7791ea8dc0ca6fe345c3af065eaa2))

## [1.1.0](https://github.com/felddy/weewx-home-assistant/compare/v1.0.0...v1.1.0) (2026-10-23)


### Bug Fixes

* Race condition in config_publisher.py: RuntimeError: dictionary changed size during iteration ([35bcbab](https://github.com/felddy/weewx-home-assistant/commit/35bcbab0463027057afd1cdc43b946e59548e4bd))


### Miscellaneous Chores

* bootstrap release-please ([67e82d6](https://github.com/felddy/weewx-home-assistant/commit/67e82d610970bd43414ef1f5a492cb21f690e1a2))
