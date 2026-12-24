# Part VII: Evaluation, Trustworthiness, and Production Governance

A service can report a shorter response time after a release simply because it now rejects difficult requests earlier. If latency is measured only for completed tasks, the slowest cases disappear from the sample. The comparison begins with the mix of submitted requests in each version and distinguishes rejection, abandonment, successful completion and unresolved outcomes.

Chapters 26–27 define the unit of evaluation and the workload. Chapter 28 examines failure propagation and recovery costs. The safety constraints in Chapter 29 apply even when a change raises the completion rate. Chapter 30 brings these findings into release decisions, monitoring and governance.

## Chapters and reading progression

| Chapter | Decision | Evidence to retain |
| --- | --- | --- |
| [Chapter 26: Agent Evaluation Methods](ch26_evaluation_methods.md) | Did the system achieve the goal within the permitted process? | Task sets, decision rules, evaluation slices, traces and independent outcome checks |
| [Chapter 27: Benchmarking, Performance Analysis, and Capacity Planning](ch27_benchmarking_capacity.md) | Under which workloads are quality, cost and latency acceptable? | Workload model, latency breakdown, capacity curves and cost definitions |
| [Chapter 28: Reliability and Failure Engineering](ch28_reliability_failure.md) | How can failures be detected, contained and resolved? | Fault injections, outcomes of in-flight operations, retry budgets and recovery checks |
| [Chapter 29: Security, System Safety, and Alignment](ch29_security_safety_alignment.md) | Which attacks or errors can breach behavioral limits? | Threat model, benign and adversarial tasks, blocked actions and external effects |
| [Chapter 30: Production Deployment, Monitoring, and Governance](ch30_production_governance.md) | Who can authorize a release, change or retirement, and on what grounds? | Release manifests, service objectives, audit trails, handovers and incident records |

Evaluation specifies what counts as success before performance and fault experiments probe the limits of the system. Security tests measure the loss of legitimate work alongside the interception rate. Operational alerts need to cover task outcomes and external effects as well as process health. Chapter 30 relates this evidence to decisions about running the service.

## Consistent measurement and limits of applicability

Comparisons across all five chapters require consistent task identifiers, versions, time units and outcome categories. Counting an unresolved timeout as a failure in one table and excluding it from another changes the denominator. A safe refusal and a completed task also warrant separate counts. [Appendix B](../appendix_b_metrics.md) defines the metrics. [Appendix E](../appendix_e_config.md) relates observations to configuration versions.

The deployment determines what needs to be verified. A single-machine sandbox cannot establish that tenant authentication, distributed cache invalidation or cross-region recovery works in production. Part VIII examines acceptance criteria in specific applications. Part IX covers testing, regression analysis and release drills. [Appendix F](../appendix_f_security.md) and [Appendix G](../appendix_g_failures.md) support reviews and incident response.
