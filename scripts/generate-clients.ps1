<#
.SYNOPSIS
  Génère les clients Java / TypeScript / Python depuis les specs OpenAPI de spec/.
.DESCRIPTION
  No-op si les specs sont absentes (génération conditionnée au juridique AFNOR — NEOTIMO-1417).
  Requiert Node.js (npx) et un JRE (openapi-generator tourne sur la JVM).
.EXAMPLE
  pwsh scripts/generate-clients.ps1 -Version 1.4.0
#>
param([string]$Version = "1.4.0")

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$specDir = Join-Path $root "spec"
$configDir = Join-Path $root "clients/generator-config"
$outDir = Join-Path $root "clients"

$flowSpec = Join-Path $specDir "flow-service.json"
$directorySpec = Join-Path $specDir "directory-service.json"

if (-not (Test-Path $flowSpec) -or -not (Test-Path $directorySpec)) {
    Write-Warning "Specs OpenAPI absentes de spec/ (flow-service.json, directory-service.json)."
    Write-Warning "Generation multi-langue ignoree -- cf. NEOTIMO-1417 (juridique des annexes AFNOR)."
    return
}

# `ReasonCode` est modélisé par la norme en oneOf[ReasonCodeEnum, string]. openapi-generator
# (typescript-fetch) gère mal ce oneOf-avec-primitive et émet un `import { string } from './string'`
# cassé (npm run build échoue). On aplatit ReasonCode en simple `string` (sa forme ouverte fidèle)
# dans des copies jetables passées au générateur — spec/ reste 1:1 avec la norme. Miroir du côté
# .NET NSwag (An.Platform.Module.XpZ12013).
#
# Écarts de la v1.4.0 compensés de la même façon :
#   - ProcessingRule : BInt2G est défini par la norme mais absent de l'énumération du swagger ;
#   - FlowType : les deux valeurs supprimées en v1.4.0 restent lisibles (plateformes en v1.3.0) ;
#   - Version : buildVersion est requis mais non décrit -> chaîne facultative.
$work = Join-Path ([System.IO.Path]::GetTempPath()) ("xpz-gen-" + [System.Guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Force -Path $work | Out-Null

function Convert-Spec {
    param([string]$Src, [string]$Dst)
    $doc = Get-Content $Src -Raw -Encoding UTF8 | ConvertFrom-Json
    $schemas = $doc.components.schemas
    if ($schemas -and ($schemas.PSObject.Properties.Name -contains 'ReasonCode') -and
        ($schemas.ReasonCode.PSObject.Properties.Name -contains 'oneOf')) {
        $desc = $schemas.ReasonCode.description
        $schemas.ReasonCode = [pscustomobject]@{ type = 'string'; description = $desc }
    }
    $extra = @{ ProcessingRule = @('BInt2G'); FlowType = @('StateTransactionReport', 'StateTransactionReportLC') }
    foreach ($name in $extra.Keys) {
        if ($schemas.PSObject.Properties.Name -contains $name) {
            $schemas.$name.enum = @($schemas.$name.enum) + @($extra[$name] | Where-Object { $_ -notin $schemas.$name.enum })
        }
    }
    if (($schemas.PSObject.Properties.Name -contains 'Version') -and
        ($schemas.Version.properties.PSObject.Properties.Name -notcontains 'buildVersion')) {
        $schemas.Version.properties | Add-Member buildVersion ([pscustomobject]@{ type = 'string'; description = 'Build version of the component' })
        $schemas.Version.required = @($schemas.Version.required | Where-Object { $_ -ne 'buildVersion' })
    }
    ($doc | ConvertTo-Json -Depth 100) | Set-Content -Path $Dst -Encoding UTF8
}

$flowFlat = Join-Path $work "flow-service.json"
$directoryFlat = Join-Path $work "directory-service.json"
Convert-Spec $flowSpec $flowFlat
Convert-Spec $directorySpec $directoryFlat
$flowSpec = $flowFlat
$directorySpec = $directoryFlat

function Invoke-Generate {
    param([string]$Generator, [string]$Spec, [string]$Out, [string]$Config, [string]$AdditionalProperties)
    Write-Host "-> $Generator : $(Split-Path $Spec -Leaf) -> $Out"
    if (Test-Path $Out) { Remove-Item -Recurse -Force $Out }
    npx --yes "@openapitools/openapi-generator-cli" generate -g $Generator -i $Spec -o $Out -c $Config --additional-properties=$AdditionalProperties
}

# TypeScript (fetch)
Invoke-Generate "typescript-fetch" $flowSpec      "$outDir/typescript/flow"      "$configDir/typescript.json" "npmName=@neotimo/xpz12013-flow,npmVersion=$Version"
Invoke-Generate "typescript-fetch" $directorySpec "$outDir/typescript/directory" "$configDir/typescript.json" "npmName=@neotimo/xpz12013-directory,npmVersion=$Version"

# Python (urllib3)
Invoke-Generate "python" $flowSpec      "$outDir/python/flow"      "$configDir/python.json" "packageName=neotimo_xpz12013_flow,projectName=neotimo-xpz12013-flow,packageVersion=$Version"
Invoke-Generate "python" $directorySpec "$outDir/python/directory" "$configDir/python.json" "packageName=neotimo_xpz12013_directory,projectName=neotimo-xpz12013-directory,packageVersion=$Version"

# Java (java.net.http)
Invoke-Generate "java" $flowSpec      "$outDir/java/flow"      "$configDir/java.json" "groupId=fr.neotimo,artifactId=xpz12013-flow,artifactVersion=$Version,invokerPackage=fr.neotimo.xpz12013.flow,apiPackage=fr.neotimo.xpz12013.flow.api,modelPackage=fr.neotimo.xpz12013.flow.model"
Invoke-Generate "java" $directorySpec "$outDir/java/directory" "$configDir/java.json" "groupId=fr.neotimo,artifactId=xpz12013-directory,artifactVersion=$Version,invokerPackage=fr.neotimo.xpz12013.directory,apiPackage=fr.neotimo.xpz12013.directory.api,modelPackage=fr.neotimo.xpz12013.directory.model"

python (Join-Path $PSScriptRoot "patch-client-metadata.py") $outDir
if ($LASTEXITCODE -ne 0) { throw "patch-client-metadata.py a echoue ($LASTEXITCODE)" }

Write-Host "OK  Clients generes dans clients/ (TypeScript, Python, Java)."
