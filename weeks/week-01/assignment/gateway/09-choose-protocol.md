# Assignment 9 — Choose the right protocol

**Difficulty:** ⭐⭐⭐ **Where:** `iot-gateway/docs/protocols.md`

## The idea

No code. You have spent the week building a REST API, and REST is the wrong answer
surprisingly often in IoT.

Choosing a protocol badly is a mistake that good code cannot repair — you find out
eighteen months later when the battery life is wrong or the system will not scale.
Engineers who can argue this are worth more than engineers who can only implement.

## What you are choosing between

| | Shape | Typically over | Good at |
|---|---|---|---|
| **REST/HTTP** | client asks, server answers | TCP | request/response, easy debugging, universal tooling |
| **MQTT** | publish/subscribe via a broker | TCP | many devices, push to many listeners, unreliable links |
| **CoAP** | REST-like but tiny | UDP | constrained devices, low power, small packets |

The difference that matters most: **who initiates**. In REST the client asks. In MQTT
the device announces, and anyone subscribed hears it.

## Your task

For each system, choose one protocol and defend it in 3–5 sentences.

### 1. Weather station

A solar-powered sensor on a remote hillside. Sends temperature, humidity and pressure
every 15 minutes. Patchy mobile signal. Must run for months on a battery.

### 2. Video surveillance

Eight cameras streaming continuously to a monitoring centre, with a web interface for
staff to review footage.

### 3. Chat application

Users send messages to each other and expect them to arrive instantly, whether or not
the recipient's app is open.

### 4. Smart thermostat

A wall unit reporting the current temperature and receiving setpoint changes from a
phone app — from anywhere in the world, within a second or two.

## For each one, address

- **Who initiates**, and how often
- **What happens when the network drops** mid-message
- **Power and bandwidth** — does it matter here?
- **How many listeners** need the same piece of data

Then answer:

> 5. Two of these four could reasonably use a protocol you did not pick. Choose the
>    closest call and argue the other side for three sentences.
>
> 6. Your gateway speaks REST. Name one concrete thing it would do better with MQTT,
>    and one thing that would get harder.

## Deliverable

`docs/protocols.md`, committed.

## Done when

- [ ] All four systems have a choice and a justification
- [ ] Every justification addresses initiation, failure, power, and listeners
- [ ] Question 5 argues genuinely against your own answer
- [ ] Question 6 is specific about your gateway, not generic

## Check yourself

```bash
python check_gateway.py --repo . 9
```

The checker confirms the document exists and covers all four systems. A human reads
the reasoning — that is the whole assignment.

## Common mistakes

- **"MQTT because it is for IoT."** That is a slogan, not a reason. The reason is publish/subscribe, small packets, and surviving a bad link.
- **Ignoring the question of who initiates.** It is the single most useful discriminator here.
- **Choosing the same protocol four times.** Possible, but then question 5 has to work very hard.
- **Streaming video over MQTT.** Think about what a broker is doing with that payload.
