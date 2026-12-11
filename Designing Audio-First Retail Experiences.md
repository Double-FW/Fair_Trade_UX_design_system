# Designing Audio-First Retail Experiences
A Layered UX Design Method for Building Screen Reader Shopper Journeys Comparable to Sighted Experiences
Based on BBC Screen Reader UX Methodology and Retail Design System Patterns
## Introduction
Most accessibility guidance focuses on components.

Retail experiences are not made of components.

They are made of journeys.

A shopper does not think:

"I need a dropdown, then a button, then a checkbox."

They think:

"I want to find a product, compare options, add it to my basket and complete my purchase."

Unfortunately, many accessibility reviews still evaluate screens as collections of components rather than as customer experiences.

The BBC's Screen Reader UX methodology provides a better starting point because it shifts focus from component compliance to the design of a complete non-visual user experience. Designers are encouraged to explicitly document content order, semantic structure, announced content, state changes, focus behaviour, landmarks and dynamic messaging rather than leaving interpretation to implementation teams.

This guide extends that approach into retail and e-commerce.

Its purpose is to help UX designers progressively build a complete screen reader shopping experience in layers, in much the same way a visual designer progressively develops a visual experience.

The objective is not merely WCAG compliance.

The objective is:

A screen reader customer should receive an experience of comparable quality, confidence, efficiency and control to that of a sighted customer.

## Core Philosophy
Do Not Design Screens. Design Conversations.
Visual interfaces communicate using:

- Layout
- Proximity
- Hierarchy
- Colour
- Typography
- Motion
- Icons
- Spatial relationships
Screen reader experiences communicate using:

- Structure
- Sequence
- Grouping
- Announcements
- Navigation
- State changes
- Context
A sighted customer can see what changed.

A screen reader customer must be told what changed.

At every point in the journey ask:

What would a customer need to hear to have the same level of understanding as a customer who can see the screen?

### The Progressive Layer Model
This methodology deliberately delays discussion of components, HTML, ARIA and code.

Those are implementation details.

The design process focuses on constructing a complete and equitable shopping experience layer by layer.

Each phase builds upon the previous phase.

Only after every layer has been documented should implementation patterns be considered.

## Phase 1: Define the Shopper Goal
Ignore interfaces.

Ignore accessibility requirements.

Ignore components.

Document:

- Why has the customer arrived?
- What are they hoping to achieve?
- What would success look like?
- What obstacles might prevent success?
Examples:

- Sign into account
- Search products
- Browse categories
- Compare products
- Create a basket
- Select delivery options
- Purchase products
- Track an order
Before designing accessibility, define customer intent.

## Phase 2: Define the Customer Narrative
Convert the task into a story.

Example:

Searching for a Product
Customer thinks about a need
Customer searches
System returns products
Customer evaluates products
Customer narrows options
Customer selects a product
Customer adds it to basket
The story should work without mentioning screens or controls.

At this stage document:

Intent
Context
Decisions
Outcomes
Expectations
## Phase 3: Define Information Architecture
Screen reader users benefit greatly from strong structure.

Document:

Pages
Home
Search
Product Details
Basket
Checkout
Sections
Search
Filters
Results
Basket Summary
Payment
Headings
Search Results
Product Filters
Basket
Delivery Options
Payment Method
A customer navigating exclusively through headings should still understand where they are.

## Phase 4: Define Groups
Visual interfaces use cards and containers.

Screen reader interfaces require meaningful grouping.

Examples:

Basket Product
Contains:

Product Name
Price
Quantity
Remove Action
Delivery Method
Contains:

Standard Delivery
Next Day Delivery
Click & Collect
Sign-In Details
Contains:

Email
Password
Remember Me
Groups communicate relationships.

Without grouping, interfaces become disconnected controls with no context.

## Phase 5: Define Reading Order
The BBC methodology places significant emphasis on announced content order.

Document exactly what should be heard first.

Example:

Good:

Basket
Basket Summary
Product Information
Quantity
Remove
Poor:

Remove
Increase Quantity
Product Name
Meaning should always be introduced before interaction.

## Phase 6: Define the Non-Visual Script
Now begin documenting what the user should hear.

Define:

Headings
Introductory content
Group names
Control names
Status information
Summaries
Think of this as writing a screenplay.

The customer is the listener.

The interface is the narrator.

## Phase 7: Define Search Experiences
Search is one of the highest-value retail experiences.

Many customers arrive with a specific objective and expect search to help them reach it as quickly as possible.

A sighted customer receives continuous feedback through:

Search suggestions
Loading indicators
Result counts
Product thumbnails
Promotional labels
The screen reader customer should receive equivalent feedback.

Search Journey Structure
Document:

Search Entry
What is being searched?

Example:

Search products

Search Suggestions
How are suggestions communicated?

Search Submission
How is the start of searching communicated?

Search Results
How are results introduced?

No Results
How is failure communicated?

Example Search Narrative
Customer enters:

Semi-skimmed milk

System communicates:

Searching products.

Then:

Results loaded.

Then:

84 products found.

Then:

Showing products 1 to 24 of 84.

The customer should never need to guess:

Whether search was performed
Whether results were found
Whether results finished loading
Search Suggestion Experience
Search suggestions should support exploration.

Document:

Suggestions Available
Example:

Five suggestions available.

Navigating Suggestions
Example:

Whole Milk. 1 of 5.

Semi-Skimmed Milk. 2 of 5.

Lactose-Free Milk. 3 of 5.

Suggestion Selected
Example:

Semi-Skimmed Milk selected.

Searching products.

No Results Experience
Document how customers recover.

Example:

No products found for Organic Blue Bananas.

Try another search term or browse categories.

The customer should always be able to continue.

## Phase 8: Define Product Discovery Experiences
Not all customers begin with search.

Many customers browse.

Document:

Category journeys
Department journeys
Recommendations
Promotions
Featured products
Previously purchased items
Category Browsing
Example:

Customer enters:

Dairy Products

Customer hears:

Dairy Products. Heading level 1.

184 products available.

This establishes orientation.

Promotions
Promotions should always be clearly identified.

Customers should understand:

Why an item is promoted
Whether content is sponsored
Whether ranking is influenced commercially
Avoid:

Hidden advertising
Blended promotional content
Ambiguous rankings
Product Listing Narratives
Each product should communicate:

Product name
Price
Availability
Key selling attributes
Available actions
Example:

Product 1 of 24.

Co-op Semi-Skimmed Milk 2 Litres.

£2.40.

In stock.

Add to basket.

Customers should never need to piece together individual fragments.

## Phase 9: Define Filter Experiences
Filtering changes the shape of the catalogue.

Customers should always understand:

Which filters exist
Which filters are active
How filters influence results
How filters can be removed
Filter Region Introduction
Example:

Product Filters.

No filters applied.

Active Filters
Example:

Two filters applied.

Brand: Co-op.

Availability: In Stock.

Filter Application
Example:

Applying filter.

Then:

Results updated.

18 products found.

Filter Removal
Example:

Brand filter removed.

Results updated.

74 products found.

Clear All Filters
Example:

All filters removed.

Showing 184 products.

Customers should understand why result counts changed.

## Phase 10: Define Sorting Experiences
Sorting changes the meaning of results.

A screen reader customer should understand:

Current situation:

Sorted by relevance.

New state:

Sorted by price low to high.

Result:

Products reordered.

Sorting Journey
Document:

Current Sort
Available Options
Selection
Result Update
New Result State
Example
Customer selects:

Price low to high.

System communicates:

Sorting products.

Then:

Products reordered.

Sorted by price low to high.

The change should never be silent.

## Phase 11: Define Pagination and Result Expansion
Large product catalogues require additional navigation.

Sighted customers can often see:

Page numbers
Current position
Remaining pages
Screen reader customers require equivalent context.

Result Position
Communicate:

Showing products 25 to 48 of 187.

This is often more meaningful than:

Page 2 of 8.

Pagination Navigation
Document:

Previous Page
Current Page
Available Pages
Next Page
Load More
Example
Customer activates:

Next page.

System communicates:

Loading page 3.

Then:

Page 3 loaded.

Showing products 49 to 72 of 187.

Load More Pattern
Document:

Before
24 products shown.

Trigger
Load 24 more products.

Completion
24 additional products loaded.

48 products now available.

Load More often provides a more understandable experience than complex page navigation.

## Phase 12: Define Loading Experiences
Loading is frequently invisible to screen reader customers.

Spinners do not communicate information.

Skeleton screens do not communicate information.

Loading must be treated as a customer communication problem.

Every Loading Interaction Requires
Start
What is happening?

Progress
If useful.

Completion
What changed?

Search Loading
Example:

Searching products.

Then:

Results loaded.

84 products found.

Filter Loading
Example:

Applying filter.

Then:

Filter applied.

12 products found.

Pagination Loading
Example:

Loading page 4.

Then:

Showing products 73 to 96 of 187.

Basket Loading
Example:

Adding item to basket.

Then:

Item added.

Basket now contains 4 items.

Checkout Loading
Example:

Loading delivery options.

Then:

Delivery options loaded.

Customers should never wonder:

Is the site broken?

Did my action work?

Should I try again?

## Phase 13: Define Basket Behaviour
The basket is the customer's working memory.

For many users it represents the centre of the purchasing journey.

Every basket interaction must clearly communicate outcome.

Document:

Add item
Remove item
Increase quantity
Decrease quantity
Save for later
Apply promotion
Delivery estimate changes
Price changes
Add To Basket
Customer action:

Add to basket.

Response:

Adding item to basket.

Then:

Item added.

Basket now contains 3 items.

Basket total £24.85.

Remove From Basket
Customer action:

Remove item.

Response:

Removing item.

Then:

Item removed.

Basket now contains 2 items.

Basket total £18.40.

Quantity Changes
Customer action:

Increase quantity.

Response:

Updating quantity.

Then:

Quantity updated to 3.

Basket total £31.20.

Basket Summary
Document:

Item count
Product total
Discounts
Delivery costs
Final total
The customer should always understand:

What is in my basket?

What will I pay?

What changed?

## Phase 14: Define Validation Experiences
Validation is one of the most misunderstood parts of accessible design.

Many teams view validation as a technical implementation concern.

Customers experience validation as a conversation.

When validation is poorly designed, customers feel:

Blamed
Confused
Stuck
Uncertain
When validation is well designed, customers feel:

Supported
Guided
Reassured
Successful
Validation Principles
Every validation message should answer:

What is wrong?
Where is the problem?
How do I fix it?
What happens when I correct it?
Validation Hierarchy
Level 1: Problem
Enter a valid postcode.

Level 2: Explanation
We need a valid postcode to calculate delivery options.

Level 3: Example
Example: M1 1AA

Level 4: Recovery
Update the postcode and try again.

Poor Validation
Invalid input.

Provides no guidance.

Better Validation
Enter a valid postcode.

Identifies the issue.

Best Validation
Enter a valid postcode, for example M1 1AA.

Explains how to recover.

Validation Across the Customer Journey
Validation should be documented for:

Login
Registration
Password Reset
Search
Address Entry
Delivery Selection
Payment
Promotion Codes
Order Confirmation
Search Validation
Example:

Customer submits an empty search.

System responds:

Enter a product name or category to search.

The message explains how to continue.

Address Validation
Example:

Customer enters an invalid postcode.

System responds:

Enter a valid postcode, for example M1 1AA.

Payment Validation
Example:

Customer enters an incomplete card number.

System responds:

Enter the full card number shown on your card.

Promotion Validation
Example:

Customer enters an expired code.

System responds:

Promotion code expired on 1 October 2026.

Enter a different code.

## Phase 15: Define Authentication Journeys
Authentication is frequently one of the most significant barriers within retail experiences.

Many organisations optimise authentication for security while unintentionally creating barriers for:

Screen reader users
Customers with cognitive disabilities
Customers with memory impairments
Customers with motor impairments
Older customers
Authentication should verify identity.

It should not create unnecessary challenges.

Authentication Journey Mapping
For every authentication process document:

Context
Why is authentication required?

Inputs
What information is required?

States
What can happen?

Recovery
What happens when things go wrong?

Sign-In Journey
Customer Goal
Access account features.

Examples:

Saved addresses
Saved payment methods
Order tracking
Loyalty benefits
Successful Sign-In Narrative
Customer enters:

Email
Password
System verifies details.

Success response:

Sign in successful.

Account overview.

The customer is transitioned smoothly into their account.

Failed Sign-In Narrative
Customer enters:

Email
Password
System cannot verify credentials.

Response:

Sign in unsuccessful.

Email address or password is incorrect.

Try again or reset your password.

A path forward is always available.

Password Reset Journey
Document:

Trigger
Verification
Completion
Re-entry into shopping journey
Example:

Password reset email sent.

Follow the instructions in your email.

The customer should understand exactly what happens next.

Session Expiry Journey
Authentication does not end at sign-in.

Session management is also part of the experience.

Example warning:

Your session will expire in 2 minutes.

Continue shopping to remain signed in.

Completion states:

Session extended.

or

Session expired.

Please sign in again.

## Phase 16: Accessible Authentication Strategy
The goal is authentication with the lowest reasonable cognitive burden.

Recommended Methods
Passkeys
Reduces memory requirements.

Password Managers
Supports accurate and efficient sign-in.

Magic Links
Reduces password requirements.

One-Time Codes
Provides temporary authentication.

Biometrics
When available and optional.

Methods Requiring Additional Evaluation
One-Time Codes
Useful but may create barriers if:

Time limits are short
Codes are difficult to retrieve
Devices are not synchronised
Methods To Avoid Where Possible
Security Questions
Relies on memory.

Knowledge Challenges
Creates unnecessary cognitive burden.

Puzzle-Based Tests
Introduces avoidable obstacles.

Unnecessary CAPTCHA Challenges
Often create disproportionate user burden.

Authentication should feel secure, not hostile.

## Phase 17: Define Basket and Checkout Continuity
A customer should never feel that one stage of checkout is disconnected from another.

Document continuity between:

Basket
Delivery
Payment
Confirmation
Customers should retain awareness of:

Basket contents
Delivery choices
Costs
Discounts
Final total
throughout the entire journey.

Persistent Summary Behaviour
Document:

Basket Total
Discounts
Delivery Costs
Final Cost
Delivery Slot
These should remain available throughout checkout.

A customer should never need to memorise information.

## Phase 18: Define Checkout Experiences
Checkout should be designed as a sequence of manageable tasks.

Not a single large form.

Step 1: Customer Details
Customer provides:

Name
Email
Phone Number
Customer understands why information is required.

Step 2: Delivery
Customer chooses:

Delivery method
Store collection
Delivery slot
Customer always understands:

Cost
Timing
Availability
Step 3: Payment
Customer chooses:

Payment method
Card details
Alternative payment services
Customer understands:

Security
Costs
Confirmation requirements
Step 4: Review
Customer confirms:

Basket contents
Delivery information
Payment information
Total cost
This acts as error prevention.

Step 5: Confirmation
Customer receives:

Order confirmation
Order reference
Delivery information
Contact information
The journey ends with confidence and closure.

## Phase 19: Define Error Handling
Errors are part of the primary customer journey.

Document every significant failure condition.

Error Framework
Every error should answer:

What failed?
Why?
What next?
Can I recover?
Example
Poor:

Error occurred.

Useful:

Payment unsuccessful.

Your bank declined the transaction.

Try a different payment method.

Common Retail Errors
Search Failure
Search unavailable.

Product Availability Change
This item is no longer available.

Delivery Slot Unavailable
Delivery slot no longer available.

Basket Update Failure
Basket could not be updated.

Authentication Failure
Sign in unsuccessful.

Payment Failure
Payment unsuccessful.

Every error should contain a recovery path.

## Phase 20: Define Retry Journeys
Recovery is part of inclusive design.

Customers should never be left at a dead end.

Retry Pattern
Failure
Something went wrong.

Explanation
Why it happened.

Retry
Allow another attempt.

Confirmation
Indicate success or continued failure.

Search Retry
Search unavailable.

Try again.

Success:

Results loaded.

24 products found.

Delivery Retry
Slot unavailable.

Choose another slot.

Success:

Delivery slot reserved.

Payment Retry
Payment unsuccessful.

Select another payment method.

Success:

Payment accepted.

## Phase 21: Define Dynamic Announcements
Dynamic events are a major source of information for sighted customers.

These events must be documented as part of the experience.

Examples:

Results updated
Sorting completed
Basket changed
Delivery slot reserved
Promotion applied
Payment processed
Document:

Trigger
Customer Impact
Announcement
Follow-Up State
This becomes the audio script for the journey.

## Phase 22: Define Order Confirmation
Order confirmation is often one of the most important moments in retail.

The customer needs certainty.

Document:

Order Number
Delivery Information
Contact Method
Next Steps
Help And Support
Example Confirmation Narrative
Thank you for your order.

Order number 123456.

Confirmation email sent.

Delivery scheduled for Tuesday between 10am and 12pm.

Track your order at any time from your account.

## Phase 23: Review for Dark and Deceptive Patterns
Inclusive design requires transparency.

Customers should understand:

What they are buying
What they will pay
What information is being collected
What commitments they are making
Accessibility and ethical design are closely connected.

Patterns to Avoid
Hidden Charges
Costs introduced late in checkout.

Artificial Scarcity
Unsupported claims such as:

Only 1 left.

Artificial Urgency
Countdown timers used to pressure decisions.

Forced Account Creation
Preventing guest checkout without genuine need.

Hidden Marketing Consent
Pre-selected checkboxes.

Confusing Discounts
Promotions requiring excessive effort to understand.

Hidden Add-Ons
Insurance or extended warranties added without explicit agreement.

Misdirected Focus
Directing attention away from important costs or decisions.

Inclusive Design Question
Ask:

Would a customer fully understand this decision if they could only hear the experience?

If not, redesign it.

## Phase 24: Research and Optimisation Framework
The first release is not the final design.

A complete guide should identify the areas requiring ongoing validation.

Search Research
Investigate:

Search success rate
Query reformulation rate
Search abandonment
Key question:

Do customers understand result updates?

Filter Research
Investigate:

Filter discovery
Filter comprehension
Filter removal behaviour
Key question:

Do customers understand why results changed?

Authentication Research
Investigate:

Sign-in success
Password reset completion
Retry frequency
Key question:

Are customers being blocked unnecessarily?

Checkout Research
Investigate:

Form completion
Validation recovery
Payment success
Key question:

Can customers recover independently from mistakes?

Basket Research
Investigate:

Awareness of basket changes
Awareness of totals
Trust in updates
Key question:

Do customers understand what happened after every action?

Dynamic Announcement Research
Investigate:

Usefulness
Annoyance
Accuracy
Key question:

Do announcements improve confidence without creating overload?

Success Metrics
Define measurable outcomes.

Examples:

Task Success
Search success
Checkout completion
Authentication completion
Recovery Success
Validation recovery
Retry success
Payment recovery
Confidence Measures
Trust
Perceived effort
Satisfaction
Comparative Experience Measures
Most important:

Can customers using screen readers achieve comparable outcomes and confidence across relevant interaction modes and contexts? Assess confidence with appropriate participant research; do not assume screen reader use and sight are mutually exclusive.

## Final Deliverable
The final output of this methodology is a Screen Reader Journey Specification.

The specification should contain:

Shopper goals
Narrative flow
Information architecture
Headings
Groups
Reading order
Search journeys
Discovery journeys
Filter journeys
Sort journeys
Pagination journeys
Loading journeys
Validation journeys
Authentication journeys
Basket journeys
Checkout journeys
Error journeys
Retry journeys
Dynamic announcements
Order confirmation journeys
Research assumptions
Optimisation opportunities
Ethical design review outcomes
Only after this document has been completed should implementation guidance be created.

At that point the team possesses the non-visual equivalent of a high-fidelity design and can confidently move into HTML, semantic structure, focus management, announcement design, live region implementation and technical accessibility engineering.
