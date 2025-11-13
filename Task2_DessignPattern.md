# Task 2 — Publish/Subscribe Notification using the **Observer Pattern**

## Pattern

**Observer** (a.k.a. Publish–Subscribe in OO form).  
A **Subject** maintains a list of **Observers** and notifies them when an event occurs.  
Observers can subscribe/unsubscribe dynamically. The subject depends only on an interface, not specific implementations.

---

## Why It Fits

- Multiple independent modules (Analytics, Alerts, Audit) react to “document upload” events.
- New modules can be added or removed without changing the uploader logic.
- Encourages loose coupling and extensibility.

---

## Structure

| Role                                      | Responsibility                                                                   |
| ----------------------------------------- | -------------------------------------------------------------------------------- |
| **Subject** (`DocumentUploader`)          | Manages observers, triggers notifications                                        |
| **Observer Interface** (`UploadObserver`) | Defines `update(event)` method                                                   |
| **Concrete Observers**                    | Implement the interface (e.g., `AnalyticsModule`, `AlertsModule`, `AuditLogger`) |
| **Event DTO**                             | Simple data object describing the upload event                                   |

---

## Pseudo-code

```pseudo
interface UploadObserver {
  update(event: UploadEvent)
}

class DocumentUploader {             # Subject
  observers = set()

  attach(o): observers.add(o)
  detach(o): observers.remove(o)

  upload(file):
    id = storage.save(file)
    event = UploadEvent(id, currentUser(), now(), extractMeta(file))
    notify(event)
    return id

  notify(event):
    for o in observers:
      o.update(event)
}

class AnalyticsModule implements UploadObserver:
  update(event): analytics.startProcessing(event.document_id)

class AlertsModule implements UploadObserver:
  update(event): notifier.sendUploadNotice(event.uploader_id, event.document_id)

class AuditLogger implements UploadObserver:
  update(event): auditLog.write("UPLOAD", event)
```

---

## Loose Coupling

- `DocumentUploader` knows only the **Observer interface**.
- Observers can be added or removed at runtime via `attach`/`detach`.
- Failures in one observer don’t affect others.
- Easy extension: async message queue (Kafka/SNS) while preserving the same pattern.
