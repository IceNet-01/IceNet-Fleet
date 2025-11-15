import { useQuery } from '@tanstack/react-query'
import { partsApi } from '@/lib/api'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Plus, Package, AlertTriangle, TrendingDown } from 'lucide-react'
import { formatCurrency } from '@/lib/utils'

export default function Parts() {
  const { data: parts, isLoading } = useQuery({
    queryKey: ['parts'],
    queryFn: async () => {
      const response = await partsApi.getAll()
      return response.data
    },
  })

  const { data: lowStockParts } = useQuery({
    queryKey: ['parts', 'low-stock'],
    queryFn: async () => {
      const response = await partsApi.getAll(true)
      return response.data
    },
  })

  if (isLoading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="text-muted-foreground">Loading parts inventory...</div>
      </div>
    )
  }

  const totalValue = parts?.reduce((sum: number, part: any) =>
    sum + (part.quantity_on_hand * part.unit_cost), 0) || 0

  const totalParts = parts?.reduce((sum: number, part: any) =>
    sum + part.quantity_on_hand, 0) || 0

  return (
    <div className="space-y-8">
      {/* Page Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Parts Inventory</h1>
          <p className="text-muted-foreground">
            Manage your parts stock and suppliers
          </p>
        </div>
        <Button>
          <Plus className="mr-2 h-4 w-4" />
          Add Part
        </Button>
      </div>

      {/* Stats */}
      <div className="grid gap-4 md:grid-cols-4">
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Total Parts</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{parts?.length || 0}</div>
            <p className="text-xs text-muted-foreground">Unique items</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Total Quantity</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{totalParts}</div>
            <p className="text-xs text-muted-foreground">In stock</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium">Inventory Value</CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{formatCurrency(totalValue)}</div>
            <p className="text-xs text-muted-foreground">At cost</p>
          </CardContent>
        </Card>
        <Card>
          <CardHeader className="pb-2">
            <CardTitle className="text-sm font-medium flex items-center gap-2">
              <AlertTriangle className="h-4 w-4 text-orange-600" />
              Low Stock
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-orange-600">
              {lowStockParts?.length || 0}
            </div>
            <p className="text-xs text-muted-foreground">Need reordering</p>
          </CardContent>
        </Card>
      </div>

      {/* Low Stock Alert */}
      {lowStockParts && lowStockParts.length > 0 && (
        <Card className="border-orange-200 bg-orange-50">
          <CardHeader>
            <CardTitle className="flex items-center gap-2 text-orange-900">
              <AlertTriangle className="h-5 w-5" />
              Low Stock Parts
            </CardTitle>
          </CardHeader>
          <CardContent>
            <div className="space-y-2">
              {lowStockParts.slice(0, 5).map((part: any) => (
                <div
                  key={part.id}
                  className="flex items-center justify-between bg-white rounded-lg p-3"
                >
                  <div>
                    <p className="font-medium text-orange-900">{part.name}</p>
                    <p className="text-sm text-orange-700">
                      Part #{part.part_number}
                    </p>
                  </div>
                  <div className="text-right">
                    <p className="font-semibold text-orange-900">
                      {part.quantity_on_hand} / {part.reorder_point}
                    </p>
                    <p className="text-xs text-orange-700">
                      Reorder: {part.reorder_quantity}
                    </p>
                  </div>
                </div>
              ))}
              {lowStockParts.length > 5 && (
                <p className="text-sm text-orange-700 text-center pt-2">
                  +{lowStockParts.length - 5} more parts need reordering
                </p>
              )}
            </div>
          </CardContent>
        </Card>
      )}

      {/* Parts List */}
      <Card>
        <CardHeader>
          <CardTitle className="flex items-center gap-2">
            <Package className="h-5 w-5" />
            Parts Inventory
          </CardTitle>
        </CardHeader>
        <CardContent>
          {parts && parts.length > 0 ? (
            <div className="space-y-3">
              {parts.map((part: any) => {
                const needsReorder = part.quantity_on_hand <= part.reorder_point
                const available = part.quantity_on_hand - part.quantity_reserved

                return (
                  <div
                    key={part.id}
                    className="flex items-start justify-between border-b pb-3 last:border-0"
                  >
                    <div className="flex-1">
                      <div className="flex items-center gap-2">
                        <p className="font-medium">{part.name}</p>
                        {needsReorder && (
                          <AlertTriangle className="h-4 w-4 text-orange-600" />
                        )}
                        {part.is_critical && (
                          <span className="text-xs px-2 py-1 rounded-full bg-red-100 text-red-700">
                            Critical
                          </span>
                        )}
                      </div>
                      <div className="mt-1 flex items-center gap-4 text-sm text-muted-foreground">
                        <span>Part #{part.part_number}</span>
                        {part.category && (
                          <span className="capitalize">{part.category}</span>
                        )}
                        {part.brand && <span>{part.brand}</span>}
                      </div>
                      <div className="mt-1 flex items-center gap-4 text-sm">
                        <span className={needsReorder ? 'text-orange-600 font-semibold' : ''}>
                          Stock: {part.quantity_on_hand}
                        </span>
                        {part.quantity_reserved > 0 && (
                          <span className="text-muted-foreground">
                            Reserved: {part.quantity_reserved}
                          </span>
                        )}
                        <span className="text-muted-foreground">
                          Available: {available}
                        </span>
                      </div>
                      {part.location && (
                        <div className="mt-1 text-sm text-muted-foreground">
                          Location: {part.location}
                        </div>
                      )}
                    </div>
                    <div className="text-right">
                      <p className="font-semibold">{formatCurrency(part.unit_cost)}</p>
                      <p className="text-xs text-muted-foreground">per unit</p>
                      {part.supplier_name && (
                        <p className="text-xs text-muted-foreground mt-1">
                          {part.supplier_name}
                        </p>
                      )}
                    </div>
                  </div>
                )
              })}
            </div>
          ) : (
            <div className="text-center py-8">
              <Package className="mx-auto h-12 w-12 text-muted-foreground mb-4" />
              <h3 className="text-lg font-semibold mb-2">No parts in inventory</h3>
              <p className="text-muted-foreground mb-4">
                Start building your parts inventory
              </p>
              <Button>
                <Plus className="mr-2 h-4 w-4" />
                Add First Part
              </Button>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  )
}
