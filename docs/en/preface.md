# Preface

Large language models let people describe a goal in ordinary language and leave software to interpret the request, find relevant information and select tools at run time. In a conventional business application, designers usually specify the commands in advance and constrain the inputs through the interface. Natural language relaxes that constraint. “Take care of this expense” could mean explaining a reimbursement rule or submitting a claim on someone’s behalf. Before the first reply, the designer faces a question of authority. Who decides what changes those words may set in motion?

Part of the difficulty in moving from language models to agentic systems lies in timing. The model sees information assembled at one instant. The action takes place later. A policy may have changed, the user may have revised the amount, or a colleague may already have submitted the claim. Even a faithful interpretation of the original request can lead to an action whose justification has expired.

Consider a user who closes a conversation after the assistant reports that a request has been submitted. The service desk has no record of it. The transcript contains a well-formed tool call and the service did return a success message. Only the receipt reveals that the service confirmed saving a draft. This small distinction changes the verdict on the entire task. An evaluation of tool invocation and a separate assessment of the fluency of the reply could both have passed.

## A systems engineering perspective

Holding inputs, tools and scoring rules fixed helps researchers identify what a reasoning method improves. In a service that operates over time, those fixed conditions become design decisions. Someone must maintain the sources, determine which state the model may see, handle revocation during a wait and establish grounds for recovery after a timeout. Applying a controlled result in the field requires finding out which conditions still hold.

Our unit of analysis is a task from its inception to its conclusion. A model can propose several actions. A controller selects among them in light of the goal, available resources and delegated authority. Feedback from the environment informs the next decision. Sometimes the value of feedback lies in ruling out an action. Discovering that a claim has already been submitted gives the system a reason to stop retrying. Designers can vary the ability to adapt to new information independently of the authority to act.

This distinction provides a basis for comparing architectures. When rules are explicit and steps predictable, a predefined workflow makes each step easy to verify. When facts are missing, sources conflict or the path depends on a new observation, bounded discretion may save work. Its value depends on which previously unresolved tasks the system can now complete, how much waiting and computation the added choices entail, and which errors become harder to detect or correct.

## Organization

Two questions run through the nine parts and 39 chapters. How does a request lead to action? What grounds do we have for believing that the action achieved its purpose? Figure FM-1 shows how the two lines of inquiry intersect.

<a id="fig-fm-1"></a>

![The nine parts progress from goals and model interaction through action, memory, coordination and runtime design to evaluation, applications and deployment. Operational evidence feeds back into design.](../images/Yu-FrontMatter-Fig01-EN.svg)

**Fig. FM-1** Organization of the handbook and the feedback from engineering practice to system design

Parts I–III begin with goals, architecture and design principles. They examine how models interpret instructions, assemble context, propose plans and invoke tools. By the time an action takes effect, the original request has undergone several transformations. Each can lose a condition. Each also offers a point at which to check it.

Parts IV–VI follow tasks across turns, participants and long-running services. Does evidence collected by one agent still apply when another receives it? When a user interrupts, which outputs can be discarded and which actions must remain on record? Memory, coordination and runtime mechanisms determine which commitments a system can sustain as circumstances change.

Parts VII and VIII examine how to measure fulfillment of those commitments and how professional practice and organizational responsibilities shape acceptable risk. Part IX puts selected claims to the test in runnable implementations, tests and release drills. If recovery can produce a duplicate effect, the remedy may reach back to the original interface design or even require narrowing the task delegated to the system.

## From one system to another

Consider the missing application at the start of this preface. Changing the reply to “Draft saved” would correct that particular error. Now suppose the next release allows the assistant to submit applications. The service accepts a submission, but the acknowledgment is lost in transit. What can the assistant tell the user? Where can it establish the outcome of the original operation before allowing another submission?

Even when submission takes just one extra tool call, it changes what the system is responsible for. A user can open a saved draft and inspect it. Once an application is submitted, another person may start processing it. The system needs a record that identifies the submission even after the conversation ends. A similar distinction arises in software development. A generated patch can await a maintainer’s review. Merging it changes the code on which others depend.

This is why the book returns to comparable tasks across different designs. Holding the goal fixed while changing a permission, a handoff or the timing of an interruption helps isolate the problem a mechanism solves. To apply a lesson in another setting, a useful starting point is a specific promise to a user. Following its consequences reveals which records must survive, which conditions need checking again and who remains responsible for the outcome.
