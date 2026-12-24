- tollbooth-dpyc 0.140.0 → 0.141.0, with the `telemetry` extra enabled
  (`tollbooth-dpyc[nostr,telemetry]`). Optional `[telemetry]` records
  request-driven OpenTelemetry metrics in process, and `service_status`
  publishes `telemetry_version` 1 and a compact `telemetry` snapshot.
  Hooks no-op when the extra is absent. An OTLP push runs only when
  `OTEL_EXPORTER_OTLP_ENDPOINT` is set.
