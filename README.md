# Helm Chart Repository for IBM webMethods Products and Components

> **Unofficial fork. Not supported by IBM.** Daniel Xu maintains this fork of [IBM/webmethods-helm-charts](https://github.com/IBM/webmethods-helm-charts). The charts and releases published here are not official IBM releases, and IBM does not support them. For IBM's own charts, use the IBM repository.

This repository contains a collection of Helm charts for various webMethods components. The section *Available Charts* provides more information about the contents. We test and develop all Helm Charts for webMethods release versions 10.15 and 11.x. The App Version specified in the charts indicates the minimum supported version only.

## Adding the Helm Chart Repository

> **This fork** publishes its own charts (with the lint, CI and BPM/Process Engine hardening fixes). To use them, add this repository:

```shell
helm repo add webmethods-xu https://xudaniel.github.io/webmethods-helm-charts/charts
helm repo update
```

To list the content of the repository, type `helm search repo webmethods-xu`

```
NAME                                    CHART VERSION   APP VERSION     DESCRIPTION
webmethods-xu/apianalyticstore          1.0.1           1.0             Analytics Store Helm Chart for Kubernetes
webmethods-xu/apicontrolplane           1.2.1           11.1            API Control Plane Helm Chart for Kubernetes
webmethods-xu/apigateway                3.16.1          10.15           API Gateway Helm Chart for Kubernetes
webmethods-xu/common                    2.0.0           1.0.0           A Library Helm Chart for grouping common logic ...
webmethods-xu/developerportal           1.1.2           10.15           webMethods Developer Portal Helm Chart for Kube...
webmethods-xu/microservicesruntime      1.6.1           10.15           Microservices Runtime (MSR) Helm Chart for Kuber...
webmethods-xu/mywebmethodsserver        1.4.2           10.15           My webMethods Server (MWS) Helm Chart for Kuber...
webmethods-xu/universalmessaging        1.5.2           10.15           Universal Messaging (UM) Helm Chart for Kubernetes
```

The original IBM repository is still available at `https://ibm.github.io/webmethods-helm-charts/charts`, but it does not contain the fixes from this fork.

- ⚠️ `terracottabigmemorymax` was moved to [https://containers.webmethods.io/charts](https://containers.webmethods.io/charts)
- ⚠️ `terracotta` was moved to [https://containers.webmethods.io/charts](https://containers.webmethods.io/charts)

## Secure & Restricted Deployments (personal fork improvements)

For production-oriented BPM / Process Engine deployments that avoid plaintext passwords and work on restricted / OpenShift clusters, see:

- [Secure Process Engine example](./microservicesruntime/examples/process-engine-secure/)
- [Combined secure BPM stack](./examples/secure-bpm/)
- [Restricted / OpenShift values](./examples/restricted-openshift/)
- [Security & Reliability Roadmap](./docs/security-reliability-roadmap.md)
- Release notes: [fork-v1.2.0](./docs/releases/fork-v1.2.0.md), [fork-v1.1.0](./docs/releases/fork-v1.1.0.md), [fork-v1.0.0](./docs/releases/fork-v1.0.0.md) · [Changelog](./CHANGELOG.md) · [Release & versioning spec](./docs/RELEASING.md) · [PRD](./docs/prd/secure-bpm-helm-charts-prd.md)

## Available Charts READMEs

Each chart has a README for *how to use* and lists some prerequisites.

| Chart Name                                                                                                              | Description              |
|-------------------------------------------------------------------------------------------------------------------------|--------------------------|
| [apigateway](./apigateway/helm/README.md)                         | API Gateway              |
| [apicontrolplane](./apicontrolplane/helm/README.md)               | API Control Plane        |
| [developerportal](./developerportal/helm/README.md)               | webMethods Developer Portal |
| [microservicesruntime](./microservicesruntime/helm/README.md)     | Microservices Runtime (MSR) |
| [mywebmethodsserver](./mywebmethodsserver/helm/README.md)         | My webMethods Server (MWS) |
| [universalmessaging](./universalmessaging/helm/README.md)         | Universal Messaging (UM) |
| [terracottabigmemorymax](https://containers.webmethods.io/charts)                                                       | Terracotta BigMemoryMax  |
| [terracotta](https://containers.webmethods.io/charts)                                                                   | Terracotta               |
| [apianalyticstore](./apianalyticstore/helm/README.md)             | Analytic Store (OpenSearch / Elasticsearch )               |

## Chart Versions

Per default, Helm uses the latest version on release installation. If you have successfully installed a webMethods release, you should notice the current used Chart version. Therefore, on further release installation or upgrades (with `helm upgrade --install`) you should use the `--version X.Y.Z` to guarantee that the same is installed everywhere.

## Utilities

To adopt Microservices Runtime for your deployment and environment or to build images, there is a collection of utilities:

| Utility | Description |
| --- | --- |
| [image-builder-dcc](./utils/image-builder-dcc/README.md) | Script to create Image for Database Component Configurator (DCC) |
| [PostgreSQL](./utils/postgresql/README.md) | Information to deploy a PostgreSQL database |
| [BPM Demo](./utils/bpm-demo/README.md) | BPM scenarios to deploy MSR as Process Engine |
| [Image Builder using Azure DevOps](./utils/image-builder-using-azure-devops/README.md) | webMethods Image builder using Azure DevOps pipelines |

## Contributing

If you want to contribute to this repository, please read the [contributing guidelines](./CONTRIBUTING.md) first.

## Useful links   

📘 Explore the Knowledge Base    
Dive into a wealth of webMethods tutorials and articles in our [IBM webMethods Hybrid Integration TechXchange Community] (https://community.ibm.com/community/user/groups/community-home?CommunityKey=82b75916-ed06-4a13-8eb6-0190da9f1bfa).  

💡 Get Expert Answers    
Stuck or just curious? Ask the webMethods experts directly on our [Forum](https://community.ibm.com/community/user/groups/community-home/digestviewer?communitykey=82b75916-ed06-4a13-8eb6-0190da9f1bfa).  

✍️ Share Your Feedback    
Your input drives our innovation. If you find a bug, please create an issue in the repository.

More to discover
* [Helm Charts: Deploying webMethods Components in Kubernetes](https://community.ibm.com/community/user/viewdocument/helm-charts-deploying-webmethods-c?CommunityKey=82b75916-ed06-4a13-8eb6-0190da9f1bfa&tab=librarydocuments)  
* [What is Develop Anywhere, Deploy Anywhere?](https://community.ibm.com/community/user/blogs/john-carter/2024/08/26/develop-anywhere-deploy-anywhere)
  
## Disclaimer

### This fork

Daniel Xu maintains the changes made in this fork, including its `fork-v*` releases. They are not official IBM releases, IBM does not support them, and they come without warranty under the repository's license. IBM's notice below is kept from the original repository and applies only to the content IBM provided there.

### IBM Public Repository Disclosure (from the original repository)

All content in these repositories including code has been provided by IBM under the associated open source software license and IBM is under no obligation to provide enhancements, updates, or support. IBM developers produced this code as an open source project (not as an IBM product), and IBM makes no assertions as to the level of quality nor security, and will not be maintaining this code going forward.
