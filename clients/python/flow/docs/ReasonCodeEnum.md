# ReasonCodeEnum

The list of reason codes / AFNOR codes / Descr.      | API Enumerate         | AFNOR / PPF      | Description                                                   |     |-----------------------|------------------|---------------------------------------------------------------|     | EmptyAttachment       | IRR_VID_PJ       | One or more attachments are empty                             |     | AttachmentTypeError   | IRR_EXT_DOC      | The type or extension of one of attachments is not compliant  |     | EmptyFlow             | IRR_VID_F        | The binary flow is empty                                      |     | OtherTechnicalError   | AUTRE            | Other technical error                                         |     | InvalidSchema         | IRR_SYNTAX       | Invalid XML schema                                            |     | FileSizeExceeded      | IRR_TAILLE_F     | File size limit reached.                                      |     | FlowTypeError         | IRR_TYPE_F       | The flow type and/or extension are not compliant              |     | AlreadyExistingFlow   |    N/A           | The flow has already been sent and received                   |     | VirusFound            | IRR_ANTIVIRUS    | Presence of a virus                                           |     | ChecksumMismatch      |    N/A           | Checksum provided is different from computed one              |     | InvoiceLCInvalidStatus| REJ_INC          | One or more statuses are inconsistent                         |     | InvoiceLCStatusError  | REJ_INEX         | One or more statuses are incorrect or not allowed             |     | InvoiceLCRuleError    | REJ_RG           | One or more rules are not matched                             |     | InvoiceLCAccessDenied | REJ_HAB          | One of the request is not authorized and requests permissions |     | InvoiceLCAmountError  | REJ_ENCAISSEMENT | One or more amounts are not consistent in regards to the VAT  |     |-----------------------|------------------|---------------------------------------------------------------|

## Enum

* `EMPTYATTACHMENT` (value: `'EmptyAttachment'`)

* `ATTACHMENTTYPEERROR` (value: `'AttachmentTypeError'`)

* `EMPTYFLOW` (value: `'EmptyFlow'`)

* `OTHERTECHNICALERROR` (value: `'OtherTechnicalError'`)

* `INVALIDSCHEMA` (value: `'InvalidSchema'`)

* `FILESIZEEXCEEDED` (value: `'FileSizeExceeded'`)

* `FLOWTYPEERROR` (value: `'FlowTypeError'`)

* `ALREADYEXISTINGFLOW` (value: `'AlreadyExistingFlow'`)

* `VIRUSFOUND` (value: `'VirusFound'`)

* `CHECKSUMMISMATCH` (value: `'ChecksumMismatch'`)

* `INVOICELCINVALIDSTATUS` (value: `'InvoiceLCInvalidStatus'`)

* `INVOICELCSTATUSERROR` (value: `'InvoiceLCStatusError'`)

* `INVOICELCRULEERROR` (value: `'InvoiceLCRuleError'`)

* `INVOICELCACCESSDENIED` (value: `'InvoiceLCAccessDenied'`)

* `INVOICELCAMOUNTERROR` (value: `'InvoiceLCAmountError'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


