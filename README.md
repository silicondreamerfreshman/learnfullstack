# EventHub — Campus Event Registration

A CST304 Full-Stack project. (Replace this with your own team's project idea.)

## User Stories
- As a student, I want to see a list of events so I know what is happening.
- As a student, I want to register for an event to reserve my seat.
- As a student, I want to see the events I registered for.
- As an admin, I want to create and manage events.

## Features (MoSCoW)
- Must: event list, register, login/logout, admin creates events
- Should: "My events" page, seats remaining
- Could: search/filter, event images
- Won't: online payment (this semester)

## Database
- users (id, username, password, is_staff)
- events (id, title, location, date, seats)
- registrations (id, user_id FK, event_id FK)  — one event has many registrations
