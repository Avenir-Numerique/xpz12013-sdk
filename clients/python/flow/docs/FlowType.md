# FlowType

- Invoice flow types : F2, F8, F9   - `CustomerInvoice`: a non-self-billed outgoing invoice or a self-billed incoming invoice   - `SupplierInvoice`: a non-self-billed incoming invoice or self-billed outgoing invoice - SC to PA Invoice Lifecycle CDAR flow types : F6   - `CustomerInvoiceLC`: a lifecycle (CDAR) related to a customer invoice   - `SupplierInvoiceLC`: a lifecycle (CDAR) related to supplier invoice - PA to DFH Invoice Lifecycle CDAR flow types : F6   - `StateCustomerInvoiceLC`: a customer invoice LC sent to DFH   - `StateSupplierInvoiceLC`: a supplier invoice LC sent to DFH - SC to PA ereporting flow types : F10.X   - `AggregatedCustomerTransactionReport`: a transaction e-reporting flow containing aggregated B2C sales (FRR 10.3)   - `UnitaryCustomerTransactionReport`: a transaction e-reporting flow containing international B2B sales or a B2C transaction flow reported individually (FRR 10.1)   - `AggregatedCustomerPaymentReport`:  an e-reporting of flow containing collections linked to B2C sales (FRR 10.4)   - `UnitaryCustomerPaymentReport`:     an e-reporting of flow containing collections linked to unit international B2B sales or B2C sales (FRR 10.2)   - `UnitarySupplierTransactionReport`: a transaction e-reporting flow containing international B2B purchases (FRR 10.1)   - `MultiFlowReport`:                  an e-reporting flow which contains at least 2 different flow types (FRR 10) - PA to DFH ereporting flow types : F1   - `StateCustomerInvoice`: a reporting flow 1 sent to DFH related to an invoice of type ‘CustomerInvoice’   - `StateSupplierInvoice`: a reporting flow 1 sent to DFH related to an invoice of type ‘SupplierInvoice’ for self-billing - PA to DFH ereporting flow types : F10   - `StateCustomerTransactionReport`: a transaction e-reporting flow 10.1 for B2B sales or 10.3 sent to the DFH   - `StateSupplierTransactionReport`: a transaction e-reporting flow 10.1 for B2B purchases sent to the DFH             - `StatePaymentReport`:             a payment e-reporting flow 10.2 or 10.4 sent to DFH - DFH to PA ereporting lifcycle flow types : F6   - `StateCustomerTransactionReportLC`: a lifecycle for a StateCustomerTransactionReport flow       - `StateSupplierTransactionReportLC`: a lifecycle for a StateSupplierTransactionReport flow                 - `StatePaymentReportLC`:             a lifecycle for a StatePaymentReport flow     - Undefined flow type when in process or in error   - `Undefined`:            Not yet defined when in Pending state or unable to define when in Error state

## Enum

* `CUSTOMERINVOICE` (value: `'CustomerInvoice'`)

* `SUPPLIERINVOICE` (value: `'SupplierInvoice'`)

* `CUSTOMERINVOICELC` (value: `'CustomerInvoiceLC'`)

* `SUPPLIERINVOICELC` (value: `'SupplierInvoiceLC'`)

* `STATECUSTOMERINVOICELC` (value: `'StateCustomerInvoiceLC'`)

* `STATESUPPLIERINVOICELC` (value: `'StateSupplierInvoiceLC'`)

* `AGGREGATEDCUSTOMERTRANSACTIONREPORT` (value: `'AggregatedCustomerTransactionReport'`)

* `UNITARYCUSTOMERTRANSACTIONREPORT` (value: `'UnitaryCustomerTransactionReport'`)

* `AGGREGATEDCUSTOMERPAYMENTREPORT` (value: `'AggregatedCustomerPaymentReport'`)

* `UNITARYCUSTOMERPAYMENTREPORT` (value: `'UnitaryCustomerPaymentReport'`)

* `UNITARYSUPPLIERTRANSACTIONREPORT` (value: `'UnitarySupplierTransactionReport'`)

* `MULTIFLOWREPORT` (value: `'MultiFlowReport'`)

* `STATECUSTOMERINVOICE` (value: `'StateCustomerInvoice'`)

* `STATESUPPLIERINVOICE` (value: `'StateSupplierInvoice'`)

* `STATECUSTOMERTRANSACTIONREPORT` (value: `'StateCustomerTransactionReport'`)

* `STATECUSTOMERTRANSACTIONREPORTLC` (value: `'StateCustomerTransactionReportLC'`)

* `STATESUPPLIERTRANSACTIONREPORT` (value: `'StateSupplierTransactionReport'`)

* `STATESUPPLIERTRANSACTIONREPORTLC` (value: `'StateSupplierTransactionReportLC'`)

* `STATEPAYMENTREPORT` (value: `'StatePaymentReport'`)

* `STATEPAYMENTREPORTLC` (value: `'StatePaymentReportLC'`)

* `UNDEFINED` (value: `'Undefined'`)

* `STATETRANSACTIONREPORT` (value: `'StateTransactionReport'`)

* `STATETRANSACTIONREPORTLC` (value: `'StateTransactionReportLC'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


