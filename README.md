# Free Tailwind landing page template

![Simple TailwindCSS template preview](https://github.com/cruip/tailwind-landing-page-template/assets/2683512/f9a98fab-a1bc-4fb5-8572-4de0b6bd932a)

**Simple Light** is a free landing page template built on top of **TailwindCSS** and fully coded in **React** / **Next.js**. Simple light is designed to provide all the basic components a developer need to create a landing page for SaaS products, online services, and more.

**UPDATE 2025-02-04** Added Tailwind v4 support!

Use it for whatever you want, and be sure to reach us out on X if you build anything cool/useful with it.
Created and maintained with ❤️ by [Cruip.com](https://cruip.com/).

_Version 1.3.3 built with Tailwind CSS and React + Vite is available [here](https://github.com/cruip/tailwind-landing-page-template/releases/tag/1.3.3)._

## Live demo

Check the live demo here 👉️ [https://simple.cruip.com/](https://simple.cruip.com/)

## Simple Pro

[![Simple Pro](https://github.com/cruip/tailwind-landing-page-template/assets/2683512/992be2ba-3de7-4838-be41-12e85686c193)](https://cruip.com/)

## Design files

If you need the design files, you can download them from Figma's Community 👉 https://bit.ly/3HOZMpf

## Usage

This is a [Next.js](https://nextjs.org/) project bootstrapped with [`create-next-app`](https://github.com/vercel/next.js/tree/canary/packages/create-next-app).

### Getting Started

First, run the development server:

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

Open [http://localhost:3000](http://localhost:3000) with your browser to see the result.

You can start editing the page by modifying `app/page.tsx`. The page auto-updates as you edit the file.

[API routes](https://nextjs.org/docs/api-routes/introduction) can be accessed on [http://localhost:3000/api/hello](http://localhost:3000/api/hello). This endpoint can be edited in `pages/api/hello.ts`.

The `pages/api` directory is mapped to `/api/*`. Files in this directory are treated as [API routes](https://nextjs.org/docs/api-routes/introduction) instead of React pages.

This project uses [`next/font`](https://nextjs.org/docs/basic-features/font-optimization) to automatically optimize and load Inter, a custom Google Font.

### Run locally with Podman Desktop

Start the Podman machine in Podman Desktop, then run these commands from the repository:

```sh
npm run podman:build
npm run podman:run
```

Open [http://localhost:3000](http://localhost:3000). The image appears as `tailwind-landing-page:local` in Podman Desktop, and the container is named `tailwind-landing-page`.

Manage the container directly with the Podman CLI:

```sh
podman ps --all --filter name=tailwind-landing-page
podman logs --follow --tail 100 tailwind-landing-page
podman stop tailwind-landing-page
```

Running `npm run podman:run` again replaces the existing named container. Rebuild the image after changing the app.

### Learn More

To learn more about Next.js, take a look at the following resources:

- [Next.js Documentation](https://nextjs.org/docs) - learn about Next.js features and API.
- [Learn Next.js](https://nextjs.org/learn) - an interactive Next.js tutorial.

You can check out [the Next.js GitHub repository](https://github.com/vercel/next.js/) - your feedback and contributions are welcome!

### Deploy on Vercel

The easiest way to deploy your Next.js app is to use the [Vercel Platform](https://vercel.com/new?utm_medium=default-template&filter=next.js&utm_source=create-next-app&utm_campaign=create-next-app-readme) from the creators of Next.js.

Check out our [Next.js deployment documentation](https://nextjs.org/docs/deployment) for more details.

### Deploy to AWS ECS

The GitHub Actions workflow in `.github/workflows/terraform.yml` builds the app as a Docker image, pushes it to ECR, and deploys it to ECS Fargate behind an Application Load Balancer. It also packages the Python API, uploads the ZIP to S3, and deploys the Lambda function from that S3 object when changes are pushed to `main`.

Before deploying, configure:

- The Terraform state bucket named in `infra/terraform/main.tf`; it must already exist.
- A default VPC with at least two subnets in different Availability Zones.
- The `AWS_ROLE_ARN` GitHub Actions secret. Its IAM role must trust this repository's GitHub Actions OIDC identity and allow Terraform to manage the configured AWS resources, push images to ECR, access the Terraform state bucket, and pass the ECS and Lambda execution roles.
- The `LAMBDA_ARTIFACT_BUCKET` GitHub Actions repository variable. The bucket must already exist in `ap-southeast-2`, and the `AWS_ROLE_ARN` role must allow `s3:PutObject` and `s3:GetObject` to `arn:aws:s3:::<bucket-name>/python-api/*`.
- The `LAMBDA_EXECUTION_ROLE_ARN` GitHub Actions repository variable. The referenced role is managed by the infrastructure bootstrap project and must trust `lambda.amazonaws.com`. Since this project creates `/aws/lambda/tailwind-python-api` and `/aws/lambda/tailwind-skinkandy-gold-transform` with seven-day retention, the role needs `logs:CreateLogStream` and `logs:PutLogEvents` on those log groups and their streams, `s3:GetObject` on `arn:aws:s3:::tailwind-landing-page-skinkandy-data-715831355634/skinkandy-test-data/bronze/latest/sales.jsonl`, and `s3:PutObject` on `arn:aws:s3:::tailwind-landing-page-skinkandy-data-715831355634/skinkandy-test-data/gold/latest/events.jsonl`.

The initial deployment creates the ECR repository before building and pushing the image. The deployment URL is shown in the GitHub Actions run summary and is available with `terraform -chdir=infra/terraform output -raw app_url`. The load balancer is HTTP-only; configure an ACM certificate and HTTPS listener before using this setup for production traffic. ECS tasks use public subnets to avoid NAT gateway costs.

The Python API ZIP contains `sites.py`, `gold_events.py`, `skinkandy_gold.py`, the `repositories` package, and their dependencies at the archive root and is uploaded under `python-api/<commit-sha>/<run-id>-<attempt>.zip`. Terraform deploys the `sites.handler` Python 3.12 Lambda behind the public API Gateway HTTP API and a separate `gold_events.handler` Lambda for the S3-triggered Bronze-to-Gold transform. The API URL is shown in the GitHub Actions run summary and is available with `terraform -chdir=infra/terraform output -raw python_api_url`. The API routes are `/health`, `/api/crops`, and `/api/sales`. The HTTP API allows browser requests from the deployed load balancer and `http://localhost:3000`.

The API Gateway endpoint is public and currently has no authentication or throttling. Anyone with its URL can call the API; add an authorizer and suitable throttling before using it with private or production data. The Next.js sales page at `/sales` calls this API through a same-origin route. Terraform configures `PYTHON_API_URL` for the deployed app; for local development, set `PYTHON_API_URL` in `.env.local` to the value from `terraform -chdir=infra/terraform output -raw python_api_url`.

The Skinkandy test-data bucket is managed by Terraform as a private, AES-256-encrypted S3 bucket. After applying the Terraform infrastructure, run `npm run generate:skinkandy-data` to generate `sales.jsonl` and upload it to `s3://tailwind-landing-page-skinkandy-data-715831355634/skinkandy-test-data/bronze/latest/sales.jsonl`. The S3 `ObjectCreated` notification invokes the Gold transform Lambda, which validates and normalizes those events before writing `s3://tailwind-landing-page-skinkandy-data-715831355634/skinkandy-test-data/gold/latest/events.jsonl`. The notification is filtered to the Bronze prefix and `.jsonl` suffix, so writing Gold cannot retrigger it. The local AWS CLI needs `s3:PutObject` access to the Bronze object. S3 notifications are asynchronous; re-upload the Bronze object after applying Terraform to process data already present.

Terraform creates the Glue database `skinkandy_analytics`, its `gold_events` table, and the `skinkandy-analytics` Athena workgroup. The workgroup writes query results to the encrypted S3 bucket. Run this query in Athena for daily sales chart data:

```sql
SELECT
  event_date,
  store_id,
  SUM(quantity) AS units_sold,
  SUM(amount) AS revenue
FROM skinkandy_analytics.gold_events
GROUP BY event_date, store_id
ORDER BY event_date, store_id;
```

The local AWS identity used for Athena queries needs `athena:StartQueryExecution`, `athena:GetQueryExecution`, `athena:GetQueryResults`, and `athena:GetWorkGroup` on the workgroup; `glue:GetDatabase` and `glue:GetTable` on the catalog entries; `s3:GetObject` access to the Gold prefix; and `s3:GetObject`/`s3:PutObject` access to the Athena-results prefix. The Python API's `GET /api/sales` endpoint continues to read Bronze through `SkinkandySalesRepository` using the Lambda execution role's AWS credentials. Override `SKINKANDY_DATA_BUCKET` and `SKINKANDY_DATA_KEY` to point it at another S3 object.

If the Lambda execution role was previously created by this project's Terraform, import the existing role and its basic execution policy attachment into the bootstrap project's Terraform state before applying the bootstrap configuration. The `removed` blocks here relinquish those resources without deleting them.

Run the Python API tests with:

```bash
cd services/python-api
python -m pip install -r requirements-dev.txt
python -m pytest
```

Pull requests targeting `main` run these tests in the `Python API tests / python-api-tests` status check. The `main` branch requires this check to pass before merging.

### Support notes

This template has been developed with the App Router (`app`) and React Server Components. If you’re unfamiliar with these beta features, you can find more information about them on the Next.js beta documentation page. So, please note that any request dealing with React (e.g. extra features, customisations, et cetera) is to be considered out of the support scope.

For more information about what support covers, please see our (FAQs)[https://cruip.com/faq/].

## Credits

- [Nucleo](https://nucleoapp.com/)

## Terms and License

- Released under the [GPL](https://www.gnu.org/licenses/gpl-3.0.html).
- Copyright 2024 [Cruip](https://cruip.com/).
- Use it for personal and commercial projects, but please don’t republish, redistribute, or resell the template.
- Attribution is not required, although it is really appreciated.

## About Us

We're an Italian developer/designer duo creating high-quality design/code resources for developers, makers, and startups.

## Stay in the loop

If you would like to know when we release new resources, you can follow [@pacovitiello](https://x.com/pacovitiello) and [@DavidePacilio](https://x.com/DavidePacilio) on X, or you can subscribe to our [newsletter](https://cruip.com/newsletter/).

