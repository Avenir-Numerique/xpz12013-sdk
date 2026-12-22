# neotimo_xpz12013_flow.VersionApi

All URIs are relative to *https://api.flow.company.com/flow-service*

Method | HTTP request | Description
------------- | ------------- | -------------
[**v1_versions_get**](VersionApi.md#v1_versions_get) | **GET** /v1/versions | Get API &amp; Build versions


# **v1_versions_get**
> Version v1_versions_get()

Get API & Build versions

Get API & Build versions

### Example

* OAuth Authentication (OAuth2):
* Bearer (JWT) Authentication (BearerAuth):

```python
import neotimo_xpz12013_flow
from neotimo_xpz12013_flow.models.version import Version
from neotimo_xpz12013_flow.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://api.flow.company.com/flow-service
# See configuration.py for a list of all supported configuration parameters.
configuration = neotimo_xpz12013_flow.Configuration(
    host = "https://api.flow.company.com/flow-service"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

configuration.access_token = os.environ["ACCESS_TOKEN"]

# Configure Bearer authorization (JWT): BearerAuth
configuration = neotimo_xpz12013_flow.Configuration(
    access_token = os.environ["BEARER_TOKEN"]
)

# Enter a context with an instance of the API client
with neotimo_xpz12013_flow.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = neotimo_xpz12013_flow.VersionApi(api_client)

    try:
        # Get API & Build versions
        api_response = api_instance.v1_versions_get()
        print("The response of VersionApi->v1_versions_get:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling VersionApi->v1_versions_get: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**Version**](Version.md)

### Authorization

[OAuth2](../README.md#OAuth2), [BearerAuth](../README.md#BearerAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Version information of the API service |  -  |
**400** | Error 400 : Bad request. |  -  |
**403** | Error 403 : Forbidden. |  -  |
**500** | Error 500 : Server Internal Error. |  -  |
**503** | Error 503 : Unavailable Resource. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

