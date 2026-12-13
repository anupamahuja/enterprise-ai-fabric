# Phase 1 — Foundation acceptance criteria

- [ ] AWS CLI configured with IAM Identity Center / SSO.
- [ ] Globally unique bucket name configured locally.
- [ ] AWS Budget alert configured (notification, not spending cap).
- [ ] Terraform plan reviewed and approved.
- [ ] Private S3 bucket deployed with all public access blocks enabled.
- [ ] Bucket-owner-enforced ownership enabled.
- [ ] Default SSE-S3 encryption and versioning enabled.
- [ ] Noncurrent versions expire after 30 days.
- [ ] Bucket policy denies non-TLS requests.
- [ ] Scoped IAM policy created.
- [ ] Synthetic upload/read/delete smoke test passes.
- [ ] Security settings verified in AWS.

## Cleanup
Remove bucket objects and run `terraform destroy`. Never commit Terraform state, plan files, credentials or production data.
