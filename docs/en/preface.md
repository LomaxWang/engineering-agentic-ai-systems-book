# Preface

A user closes a conversation after an assistant reports that a request has been submitted. The service desk has no record of it. The transcript may contain a plausible explanation, a correctly formed tool call and a success message from a service that saved a draft. To find where the promise diverged from the outcome, an engineer needs to know what the user authorized, which operation ran and which observation justified the final report.

A service receipt for a saved draft explains the discrepancy. This handbook examines how to connect language models to environments where actions have consequences. Some decisions belong in a fixed workflow. Others depend on evidence acquired during execution. Designers must decide where to allow discretion and how to detect when it exceeds available evidence, authority or resources.

## Organization

Figure FM-1 can be read in two directions. Following execution, a goal passes through model interpretation and system authorization to an external effect. Following evidence back, a failure can force designers to revise the goal or withdraw authority previously delegated.

<a id="fig-fm-1"></a>

![The nine parts progress from goals and model interaction through action, memory, coordination and runtime design to evaluation, applications and deployment. Operational evidence feeds back into design.](../images/Yu-FrontMatter-Fig01-EN.svg)

**Fig. FM-1** Organization of the handbook and the feedback from engineering practice to system design

## Evidence and scope

A controlled example can isolate a failure that is difficult to observe in a production trace. A simulation can show how a queue responds to a specified arrival process. Neither tells us how often that failure or workload occurs at a particular organization. Throughout the handbook we distinguish results reported in the literature, constructed examples and measurements made under stated conditions.

The [introduction](reader_guide.md) suggests routes through the material for readers working on a particular system. The appendices collect definitions, measurement conventions, interface examples and operational records that recur across those routes.
