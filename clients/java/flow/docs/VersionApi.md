# VersionApi

All URIs are relative to *https://api.flow.company.com/flow-service*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**v1VersionsGet**](VersionApi.md#v1VersionsGet) | **GET** /v1/versions | Get API &amp; Build versions |
| [**v1VersionsGetWithHttpInfo**](VersionApi.md#v1VersionsGetWithHttpInfo) | **GET** /v1/versions | Get API &amp; Build versions |



## v1VersionsGet

> Version v1VersionsGet()

Get API &amp; Build versions

Get API &amp; Build versions

### Example

```java
// Import classes:
import fr.neotimo.xpz12013.flow.ApiClient;
import fr.neotimo.xpz12013.flow.ApiException;
import fr.neotimo.xpz12013.flow.Configuration;
import fr.neotimo.xpz12013.flow.auth.*;
import fr.neotimo.xpz12013.flow.models.*;
import fr.neotimo.xpz12013.flow.api.VersionApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.flow.company.com/flow-service");
        
        // Configure OAuth2 access token for authorization: OAuth2
        OAuth OAuth2 = (OAuth) defaultClient.getAuthentication("OAuth2");
        OAuth2.setAccessToken("YOUR ACCESS TOKEN");

        // Configure HTTP bearer authorization: BearerAuth
        HttpBearerAuth BearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("BearerAuth");
        BearerAuth.setBearerToken("BEARER TOKEN");

        VersionApi apiInstance = new VersionApi(defaultClient);
        try {
            Version result = apiInstance.v1VersionsGet();
            System.out.println(result);
        } catch (ApiException e) {
            System.err.println("Exception when calling VersionApi#v1VersionsGet");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Reason: " + e.getResponseBody());
            System.err.println("Response headers: " + e.getResponseHeaders());
            e.printStackTrace();
        }
    }
}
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
| **200** | Version information of the API service |  -  |
| **400** | Error 400 : Bad request. |  -  |
| **403** | Error 403 : Forbidden. |  -  |
| **500** | Error 500 : Server Internal Error. |  -  |
| **503** | Error 503 : Unavailable Resource. |  -  |

## v1VersionsGetWithHttpInfo

> ApiResponse<Version> v1VersionsGet v1VersionsGetWithHttpInfo()

Get API &amp; Build versions

Get API &amp; Build versions

### Example

```java
// Import classes:
import fr.neotimo.xpz12013.flow.ApiClient;
import fr.neotimo.xpz12013.flow.ApiException;
import fr.neotimo.xpz12013.flow.ApiResponse;
import fr.neotimo.xpz12013.flow.Configuration;
import fr.neotimo.xpz12013.flow.auth.*;
import fr.neotimo.xpz12013.flow.models.*;
import fr.neotimo.xpz12013.flow.api.VersionApi;

public class Example {
    public static void main(String[] args) {
        ApiClient defaultClient = Configuration.getDefaultApiClient();
        defaultClient.setBasePath("https://api.flow.company.com/flow-service");
        
        // Configure OAuth2 access token for authorization: OAuth2
        OAuth OAuth2 = (OAuth) defaultClient.getAuthentication("OAuth2");
        OAuth2.setAccessToken("YOUR ACCESS TOKEN");

        // Configure HTTP bearer authorization: BearerAuth
        HttpBearerAuth BearerAuth = (HttpBearerAuth) defaultClient.getAuthentication("BearerAuth");
        BearerAuth.setBearerToken("BEARER TOKEN");

        VersionApi apiInstance = new VersionApi(defaultClient);
        try {
            ApiResponse<Version> response = apiInstance.v1VersionsGetWithHttpInfo();
            System.out.println("Status code: " + response.getStatusCode());
            System.out.println("Response headers: " + response.getHeaders());
            System.out.println("Response body: " + response.getData());
        } catch (ApiException e) {
            System.err.println("Exception when calling VersionApi#v1VersionsGet");
            System.err.println("Status code: " + e.getCode());
            System.err.println("Response headers: " + e.getResponseHeaders());
            System.err.println("Reason: " + e.getResponseBody());
            e.printStackTrace();
        }
    }
}
```

### Parameters

This endpoint does not need any parameter.

### Return type

ApiResponse<[**Version**](Version.md)>


### Authorization

[OAuth2](../README.md#OAuth2), [BearerAuth](../README.md#BearerAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: application/json

### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** | Version information of the API service |  -  |
| **400** | Error 400 : Bad request. |  -  |
| **403** | Error 403 : Forbidden. |  -  |
| **500** | Error 500 : Server Internal Error. |  -  |
| **503** | Error 503 : Unavailable Resource. |  -  |

